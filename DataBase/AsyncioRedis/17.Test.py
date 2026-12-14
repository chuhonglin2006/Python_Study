"""
Redis 缓存综合练习：预热、查询、防护与缓存一致性。

本文件把多个缓存策略组合成一个可交互的小系统：
1. 启动时从 MySQL 加载布隆过滤器并预热 Redis；
2. 查询时依次经过布隆过滤器、本地 TTLCache、Redis、互斥锁和 MySQL；
3. 使用进程内 Future 合并同一实例中的相同请求；
4. 新增、修改、删除数据后维护布隆过滤器、Redis 和本地缓存；
5. 写操作采用缓存删除与延迟双删，降低并发读写造成的脏缓存概率。

注意这是跨多个知识点的教学整合版。多实例部署时，本地 TTLCache 无法感知其他
实例的写入，需要消息广播、版本号或更严格的一致性策略；正式系统还应统一异常
处理、观测指标和启动/关闭的资源生命周期。
"""

import asyncio,time,random,secrets
from typing import Any
from pybloom_live import ScalableBloomFilter
import redis.asyncio as async_redis
from sqlalchemy import select,Integer,String,Float,delete,update
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
from cachetools import TTLCache
from sqlalchemy.exc import IntegrityError



""" 测试: Redis 预热 + 查询 + 防穿透 雪崩 击穿 + 本地缓存 """

# 三态哨兵：MISS 表示未命中，None 表示数据库确认不存在，dict 表示正常数据。
MISS = object()
# 空值缓存
NULL_PLACEHOLDER = "NULL"
# Lua脚本
RELEASE_LOCK_LUA = """
if redis.call('get',KEYS[1]) == ARGV[1] then
    return redis.call('del',KEYS[1])
else
    return 0
end
"""
# 数据库回源次数
db_query_count = 0
# 进程内请求合并表：同一 product_id 的跟随者等待首个协程创建的 Future。
inflight:dict[int,asyncio.Future] = {}





""" Redis连接配置 """
pool = async_redis.BlockingConnectionPool(
    host="localhost",
    port=6379,
    password="1234",
    decode_responses=True,
    max_connections=50
)
redis_client = async_redis.Redis(connection_pool=pool)

""" MySQL连接配置 """
class Base(DeclarativeBase):
    """SQLAlchemy 声明式基类。"""
    pass
class Products(Base):
    """商品表模型，name 的唯一约束由数据库负责保证。"""
    __tablename__ = "products"
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(20),nullable=False,unique=True)
    price:Mapped[float] = mapped_column(Float,nullable=False)
MySQL_URL = "mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4"
async_engine = create_async_engine(MySQL_URL,echo=False)
async_session = async_sessionmaker(
    class_=AsyncSession,
    bind=async_engine,
    autoflush=False,
    expire_on_commit=False)

""" 本地缓存 """
# L1 本地缓存容量 10000、TTL 30 秒；它只覆盖当前 Python 进程。
local_cache = TTLCache(maxsize=10000,ttl=30)

""" 布隆过滤器 """
# 可扩容布隆过滤器误判率约 1%；误判只会多查一次缓存/数据库，不会漏掉已加入的元素。
products_bloom = ScalableBloomFilter(
    error_rate=0.01
)

""" 布隆过滤器初始化 """
async def load_bloom() -> None:
    """ 将MySQL的用户id添加到布隆过滤器中 """

    total = 0 # 添加条数
    last_id = 0 # ID游标
    start_time = time.time()

    async with async_session() as session:

        # 分批添加到布隆过滤器中
        while True:
            stmt = (select(Products.id).where(
                Products.id > last_id).order_by(
                Products.id).limit(500))
            result = await session.execute(stmt)
            row = result.scalars().all()
            if not row:
                break

            # 存入布隆过滤器
            for product_id in row:
                products_bloom.add(product_id)

            await asyncio.sleep(0)

            total += len(row)
            last_id = row[-1]

    print(f"布隆过滤器加载完成,共加载:{total}条数据")
    end_time = time.time()
    print(f"布隆过滤器加载耗时:{end_time - start_time}秒")

""" Redis预热 """
async def redis_warming() -> int | None:
    """
    Redis预热
    :return:加载到Redis中的数量
    """
    total = 0 # 总写入条数
    last_id = 0 # ID游标
    start_time = time.time()

    async with async_session() as session:

        # 分批读取数据 直到读取不到为止
        while True:
            stmt = (select(Products).where(
                Products.id > last_id).order_by(
                Products.id).limit(
                500))
            result = await session.execute(stmt)
            row = result.scalars().all()
            if not row:
                break

            # 存入Redis
            async with redis_client.pipeline() as pipe:

                for product in row:

                    key = f"id:{product.id}"

                    _ = pipe.hset(key,mapping={
                        "id":product.id,
                        "name":product.name,
                        "price":product.price})

                    _ = pipe.expire(key,600 + random.randint(0,300))

                await pipe.execute()

            total += len(row)
            last_id = row[-1].id

    print(f"预热完成,共计:{total}条")
    end_time = time.time()
    print(f"耗时:{end_time - start_time}秒")
    return total

""" 格式转换 """
def parse_hash(h:dict) -> Any:
    """ 将Redis的hash格式转换为统一格式 """

    # 返回了 {}
    if not h:
        return MISS
    if h.get("null") == NULL_PLACEHOLDER:
        return None
    return {
        "id":int(h["id"]),
        "name":h["name"],
        "price":float(h["price"])
    }

""" 写入缓存 """
async def write_cache(product_id:int,product:dict | None) -> None:
    """ 写入本地缓存 + Redis缓存 """
    key = f"id:{product_id}"

    async with redis_client.pipeline(transaction=True) as pipe:
        # 保证原子操作 防止写入失败留下永不过期的 Key
        if product is None:
            # 缓存空值
            _ = pipe.hset(key,mapping={"null":NULL_PLACEHOLDER})
            _ = pipe.expire(key,60 + random.randint(0,30))
        else:
            _ = pipe.hset(key,mapping=product)
            _ = pipe.expire(key,600 + random.randint(0,300))
        await pipe.execute()
    local_cache[key] = product

""" 查询数据库 """
async def query_from_db(product_id:int) -> Any | None:
    """ 查询数据库接口 """
    global db_query_count
    db_query_count += 1

    async with async_session() as session:
        stmt = select(Products).where(Products.id == product_id)
        result = (await session.execute(stmt)).scalar_one_or_none()
        if result:
            return {"id":result.id,
                    "name":result.name,
                    "price":float(result.price
                    )}
        else:
            return None

""" 判断是否命中缓存 """
async def hit_cached(product_id:int) -> Any | None:
    """ 判断是否命中本地缓存或者Redis缓存 """

    key = f"id:{product_id}"

    # 判断是否在布隆过滤器中
    if product_id not in products_bloom:
        return None

    # 判断是否在本地缓存中 是不是为空占位符
    local_cached_result = local_cache.get(key,MISS)
    if local_cached_result is not MISS:
        return local_cached_result

    # 判断是否在Redis中 是不是为空占位符
    redis_cached_result = parse_hash(await redis_client.hgetall(key))
    if redis_cached_result is not MISS:
        # 填回本地缓存
        local_cache[key] = redis_cached_result
    return redis_cached_result

""" 查询商品接口 """
async def query_product(product_id:int) -> dict | None:
    """ 查询商品接口 """

    # 参数校验 必须为正整数
    if not isinstance(product_id,int) or isinstance(product_id,bool) or product_id <= 0:
        raise ValueError("参数不合法")

    # 已有协程在查询同一个id 直接等待结果 不再去查询
    fut = inflight.get(product_id)
    if fut is not None:
        result = await fut
        return dict(result) if result is not None else None

    # 第一个来的注册 Future 让后来的等待
    fut = asyncio.get_running_loop().create_future()
    inflight[product_id] = fut

    key = f"id:{product_id}"
    lock_key = f"lock:{key}"
    token = secrets.token_hex(8)

    try:
        # 先检查是否命中缓存
        cache_result = await hit_cached(product_id)
        if cache_result is MISS:
            # 未命中缓存 准备抢锁
            for _ in range(100):
                got_lock = await redis_client.set(lock_key,token,nx=True,ex=10)

                # 抢到锁
                if got_lock:
                    # 二次检查
                    try:
                        redis_cache_result = parse_hash(await redis_client.hgetall(key))
                        if redis_cache_result is not MISS:
                            local_cache[key] = redis_cache_result
                            cache_result = redis_cache_result
                        else:
                            # 二次检查没有结果 准备查询数据接
                            db_result = await query_from_db(product_id)
                            await write_cache(product_id,db_result)
                            cache_result = db_result

                    finally:
                        # 释放锁
                        await redis_client.eval(RELEASE_LOCK_LUA,1,lock_key,token)

                    break

                # 没抢到锁 让出事件循环
                await asyncio.sleep(0.1)

                # 查看缓存是否已经重建

                redis_cached_result = parse_hash(await redis_client.hgetall(key))
                if redis_cached_result is not MISS:
                    local_cache[key] = redis_cached_result
                    cache_result = redis_cached_result
                    # 别人建好缓存了 跳出循环
                    break
            else:
                raise TimeoutError(f"等待重建超时:{key}")

        # 通知所有跟随者
        fut.set_result(cache_result)

    except asyncio.CancelledError:
        # 领头协程被取消 跟随者也要被唤醒
        fut.set_exception(RuntimeError("领头请求被取消"))
        fut.exception()
        raise
    except Exception as e:
        # 将异常传递给跟随者
        fut.set_exception(e)
        fut.exception()
        raise
    finally:
        # 清理
        inflight.pop(product_id,None)
    if isinstance(cache_result,dict):
        return dict(cache_result) if cache_result is not None else None
    return None

""" 删除商品接口 """
async def delete_product(product_id:int,delay:float = 0.5) -> bool:
    """ 删除商品接口 抢锁 -> 删除数据库 -> 删缓存  """

    # 判断参数合法性
    if not isinstance(product_id,int) or isinstance(product_id,bool) or product_id <= 0:
        raise ValueError("参数不合法")

    key = f"id:{product_id}"
    lock_key = f"lock:{key}"
    token = secrets.token_hex(8)

    # 抢锁
    for _ in range(100):
        if await redis_client.set(lock_key,token,nx=True,ex=10):
            break
        await asyncio.sleep(0.05)
    else:
        raise TimeoutError(f"获取锁超时:{lock_key}")

    try:
        # 先删除数据库
        async with async_session() as session:
            async with session.begin():
                result = await session.execute(
                    delete(Products).where(Products.id == product_id)
                )
                deleted = result.rowcount > 0

        # 删除缓存
        await redis_client.unlink(key)

        local_cache.pop(key,None)

    finally:
        # 释放锁
        await redis_client.eval(RELEASE_LOCK_LUA,1,lock_key,token)

    # 兜底 延迟双删除 直接等完在删
    if not deleted:
        return False

    await asyncio.sleep(delay)
    await redis_client.unlink(key)
    local_cache.pop(key,None)

    return deleted

""" 更新商品接口 """
async def update_product(product_id:int,new_name:str | None,new_price:float | None,delay:float = 0.5) -> bool:
    """ 更新商品 : 抢锁 -> 更新数据库 -> 删缓存 -> 延迟双删
    更新时不主动重建缓存原因: 1.容易写回旧值 2.更新后的数据可能没有人查询 直到过期 3.写路径变慢 变复杂
    更新后 不重建缓存 这种方法叫做: 懒加载 ,等下一次读请求发现未命中回源重建

    只有极少数情况下需要主动重建缓存: 1.超级热点商品 哪怕一次回源的延迟都不能接受
                                2.更新很频繁且读也很频发 希望缓存常驻
    """

    # 判断参数合法性
    if not isinstance(product_id,int) or isinstance(product_id,bool) or product_id <= 0:
        raise ValueError("参数不合法")

    # 只更新传入的字段
    new_values = {}
    if new_name is not None:
        new_values["name"] = new_name
    if new_price is not None:
        new_values["price"] = new_price
    if not new_values:
        raise ValueError("没有要更新的字段")


    key = f"id:{product_id}"
    lock_key = f"lock:{key}"
    token = secrets.token_hex(8)


    # 抢锁
    for _ in range(100):
        if await redis_client.set(lock_key,token,nx=True,ex=10):
            break
        await asyncio.sleep(0.05)
    else:
        raise TimeoutError(f"获取锁超时:{lock_key}")

    try:
        # 先更新数据库
        async with async_session() as session:
            async with session.begin():
                result = await session.execute(
                    update(Products).where(
                        Products.id == product_id
                    ).values(**new_values)
                )
                updated = result.rowcount > 0

        # 删除缓存
        await redis_client.unlink(key)
        local_cache.pop(key,None)
    finally:
        # 释放锁
        await redis_client.eval(RELEASE_LOCK_LUA,1,lock_key,token)

    # 兜底 双延迟删除
    await asyncio.sleep(delay)
    await redis_client.unlink(key)
    local_cache.pop(key,None)

    return updated

""" 增加商品接口 """
async def add_product(name:str,price:float) -> int:
    """ 添加商品 写入数据库 -> 加入布隆 -> 删除可能存在的空值缓存 """

    # 校验参数合法性
    if not isinstance(name,str) or not name or len(name) > 20:
        raise ValueError("商品名称不合法")
    if isinstance(price,bool) or not isinstance(price,(int,float)) or price < 0:
        raise ValueError("价格不合法")

    # 写入数据库
    async with async_session() as session:
        async with session.begin():
            product = Products(name=name,price=price)
            session.add(product)
            await session.flush()
            product_id = product.id

    # 加入布隆过滤器
    products_bloom.add(product_id)

    # 删除可能存在的缓存空值
    key = f"id:{product_id}"
    await redis_client.unlink(key)
    local_cache.pop(key,None)

    return product_id






async def main():
    """ 主函数 """

    # 加载布隆过滤器
    await load_bloom()

    # 预热缓存
    await redis_warming()

    try:
        while True:
            print("1.查询商品\n"
                "2.删除商品\n"
                "3.修改商品\n"
                "4.添加商品\n"
                "5.退出")
            try:
                choice = int(input("请输入选择:"))

                if choice == 1:
                    product_id = int(input("请输入商品ID:"))
                    query_products_start_time = time.time()
                    result = await query_product(product_id)
                    query_products_end_time = time.time()
                    print(f"商品信息:{result},查询耗时:{query_products_end_time - query_products_start_time}s")

                elif choice == 2:
                    product_id = int(input("请输入商品ID:"))
                    delete_products_start_time = time.time()
                    result = await delete_product(product_id)
                    delete_products_end_time = time.time()
                    print(f"删除结果:{result},耗时:{delete_products_end_time - delete_products_start_time}s")

                elif choice == 3:
                    product_id = int(input("请输入要更新的id:"))
                    filed = input("请输入要更新的字段:")
                    if filed == "name":
                        name = input("请输入name新值:")
                        update_product_start_time = time.time()
                        result = await update_product(product_id,name,None)
                        update_product_end_time = time.time()
                        print(f"更新结果:{result},耗时:{update_product_end_time - update_product_start_time}s")

                    elif filed == "price":
                        price = float(input("请输入price新值:"))
                        update_product_start_time = time.time()
                        result = await update_product(product_id,None,price)
                        update_product_end_time = time.time()
                        print(f"更新结果:{result},耗时:{update_product_end_time - update_product_start_time}s")
                    else:
                        raise ValueError("字段不存在")

                elif choice == 4:
                    name = input("请输入商品名称:")
                    price = float(input("请输入商品价格:"))
                    add_product_start_time = time.time()
                    result = await add_product(name,price)
                    add_product_end_time = time.time()
                    print(f"添加{result}成功,耗时:{add_product_end_time - add_product_start_time}s")


                elif choice == 5:
                    break

                else:
                    print("选项无效")

            except IntegrityError:
                print("商品名称已存在")
            except ValueError as e:
                print(f"输入有误:{e}")
            except Exception as e:
                print(f"操作失败:{type(e).__name__}: {e}")

    finally:
        await redis_client.aclose()
        await async_engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())













































































































