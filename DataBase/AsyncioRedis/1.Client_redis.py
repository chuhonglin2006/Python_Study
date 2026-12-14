"""
redis.asyncio 基础客户端示例。

本文件演示创建异步 Redis 客户端、PING 健康检查、SET/GET 读写以及关闭连接。
decode_responses=True 让 GET 返回 Python str；关闭后应为 bytes。

客户端对象内部会使用连接池。脚本结束时必须 aclose()，以释放连接和其他异步资源。
"""

import asyncio
import redis.asyncio as redis

async def main():
    """连接本地 Redis，执行一次健康检查和基础字符串读写。"""
    redis_client = redis.Redis(
        host="localhost", # ip地址
        port=6379, # 端口
        password="1234", # 密码
        db=0, # 选择数据库
        decode_responses=True # 返回内容解码
    )

    try:
        await redis_client.ping() # 发送ping指令 成功返回True
        print("Redis连接成功")
    except Exception as error:
        print(f"连接失败:{error}")

    await redis_client.set("1","Hello Redis") # 1是键后面的是值
    result = await redis_client.get("1") # 通过键获得值
    print(result)
    # 关闭客户端管理的连接池；即使前面的 ping 失败，也仍应关闭已创建的资源。
    await redis_client.aclose() # 关闭redis连接

asyncio.run(main())
