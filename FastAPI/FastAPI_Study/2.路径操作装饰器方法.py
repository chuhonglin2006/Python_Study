"""
FastAPI HTTP 方法装饰器示例。

同一个 URL 路径可以注册不同的 HTTP 方法。@app.get、@app.post、@app.put、
@app.delete 分别把对应方法的请求交给下面的异步处理函数。

FastAPI 根据函数签名和返回值自动生成接口文档，并默认提供 /docs（Swagger UI）
和 /redoc 两个文档入口。
"""

from fastapi import FastAPI
import uvicorn


app = FastAPI()




@app.get('/get')
async def func_get():
    """处理 GET /get，通常用于读取资源。"""
    return {'get方法'}


@app.post('/post')
async def func_post():
    """处理 POST /post，通常用于创建资源。"""
    return {'post方法'}


@app.put('/put')
async def func_put():
    """处理 PUT /put，通常用于整体更新资源。"""
    return {'put方法'}


@app.delete('/delete')
async def func_delete():
    """处理 DELETE /delete，通常用于删除资源。"""
    return {'delete方法'}



if __name__ == '__main__':
    uvicorn.run(app)
