"""
app_1 子路由模块。

APIRouter 与 FastAPI 有相似的装饰器 API，但它本身不是完整服务器；应由 main.py
通过 include_router() 挂载到主应用。
"""

from fastapi import APIRouter
import uvicorn


app_1 = APIRouter()


@app_1.get('/get')
async def func_1():
    """处理挂载后的 GET 请求，返回值用于演示子路由隔离。"""
    return {'app_1中的get'}


@app_1.put('/put')
async def func_2():
    """处理挂载后的 PUT 请求。"""
    return {'app_1中的put'}


if __name__ == '__main__':
    # APIRouter 通常不作为服务器入口；直接运行仅用于演示，正式入口是 main.py。
    uvicorn.run(app_1)
