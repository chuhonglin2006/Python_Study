"""
直接访问 Starlette Request 对象的示例。

Request 提供 URL、客户端地址、请求头、Cookie 等原始 HTTP 信息。FastAPI 会把
处理函数中类型为 Request 的参数自动注入，而不把它当作请求体或查询参数。
"""

from fastapi import FastAPI,Request
import uvicorn


app = FastAPI()



@app.get('/items')
async def func(request:Request):
    """读取请求元数据并转为便于观察的字典。"""
    return {
        'URL':request.url,
        'IP':request.client.host,
        'Port':request.client.port,
        'Head':request.headers.get('user-agent'),
        'Cookies':request.cookies
    }



if __name__ == '__main__':
    uvicorn.run(app)
