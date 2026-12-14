"""
Redis 异步客户端的三种创建方式。

1. redis.Redis(...) 自动创建内部连接池；
2. redis.from_url(...) 从统一 URL 创建客户端；
3. 显式 ConnectionPool 后传给 Redis，便于集中控制最大连接数、超时和健康检查。

当前真正使用并关闭的是 redis_pool_3；前两个客户端对象仅用于展示构造方式，没有
执行网络操作。实际项目应统一客户端生命周期，避免为每个请求重复创建连接池。
"""

import redis.asyncio as redis
import asyncio


# 1.直接创建(内部自动建池)
redis_pool_1 = redis.Redis(
    host="localhost",
    port=6379,
    password="1234",
    decode_responses=True,
    db=0
)

# 2.从 URL 创建
redis_pool_2 = redis.from_url("redis://:123456@localhost:6379/0", decode_responses=True)

# 3.显式连接池,便于控制参数
pool = redis.ConnectionPool(
    host="localhost",
    port=6379,
    password="1234",
    max_connections=50, # 最大连接数
    decode_responses=True,
    socket_timeout=5,            # 读写超时时间
    socket_connect_timeout=3,    # 连接超时时间
    health_check_interval=30,    # 空闲连接定期 PING 检测
)
redis_pool_3 = redis.Redis(connection_pool=pool)

async def main():
    """使用 async with 管理第三个 Redis 客户端的生命周期。"""
    # async with 退出时自动关闭客户端，并释放显式连接池中的资源。
    async with redis_pool_3 as r:
        try:
            await r.ping()
            print("Redis连接成功")
        except Exception as error:
            print(f"连接失败:{error}")

asyncio.run(main())
