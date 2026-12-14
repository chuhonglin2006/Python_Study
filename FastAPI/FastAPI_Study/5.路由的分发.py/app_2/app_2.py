"""
app_2 子路由模块。

本模块与 app_1 保持相同接口结构，便于对照学习“按业务拆分路由、由主应用统一
挂载”的组织方式。
"""

from fastapi import APIRouter
import uvicorn


app_2 = APIRouter()


@app_2.get('/get')
async def func_1():
    """处理 app_2 下的 GET 请求。"""
    return {'app_2中的get'}


@app_2.put('/put')
async def func_2():
    """处理 app_2 下的 PUT 请求。"""
    return {'app_2中的put'}


if __name__ == '__main__':
    # 正式运行应启动根目录 main.py 中的主 app。
    uvicorn.run(app_2)
