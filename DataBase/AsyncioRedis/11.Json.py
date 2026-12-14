"""
使用 JSON 字符串在 Redis 中保存 Python 对象。

Redis 自身的基础 String 不理解 Python 字典，因此写入前用 json.dumps 序列化，
读取后用 json.loads 反序列化。ensure_ascii=False 可保留中文原文。

代码检查 raw is not None，区分“缓存未命中”和“缓存中确实是 JSON null”；
真实项目还应处理损坏 JSON，并在数据结构变化时考虑版本字段。
"""

import redis.asyncio as redis
import asyncio
import json

# Json的存取与序列化


pool = redis.ConnectionPool(
    host="localhost",
    port=6379,
    password="1234",
    decode_responses=True
)

redis_pool = redis.Redis(connection_pool=pool)

async def main():
    """演示字典的 JSON 序列化写入与安全读取。"""
    async with redis_pool as r:
        user = {'id':1,'name':'Mike','tags':['a','b'],'active':True}

        await r.set("user:1",json.dumps(user,ensure_ascii=False)) # 将字典转化为字符串

        raw = await r.get("user:1")
        user_obj = json.loads(raw) if raw is not None else None # 判断是否命中 在还原成字典
        print(user_obj)


asyncio.run(main())
