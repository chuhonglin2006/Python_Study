"""
FastAPI 最小应用示例。

执行流程：
1. FastAPI() 创建 ASGI 应用对象；
2. @app.get('/') 把 GET / 请求映射到异步函数 func；
3. 函数返回的字典会被 FastAPI 自动序列化为 JSON；
4. uvicorn.run(app) 启动开发服务器。

实际开发通常从命令行运行 `uvicorn 模块名:app --reload`，这样模块可以被导入，
并能在启动入口之外复用 app。
"""

# 导入FastAPI的软件包
from fastapi import FastAPI
import uvicorn



# 实例化FastAPI这个类
app = FastAPI()


# 路由映射
@app.get('/')
# 路由下要执行的函数
async def func():
    """处理根路径 GET 请求，并返回一个会被编码成 JSON 的对象。"""
    return {'Hello World'}


# 启动
if __name__ == '__main__':
    # 直接运行本文件时启动 Uvicorn；生产部署应使用配置文件或命令行参数。
    uvicorn.run(app)
