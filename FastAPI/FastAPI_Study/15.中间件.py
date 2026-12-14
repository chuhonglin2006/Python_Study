"""
HTTP 中间件执行顺序示例。

中间件包围整个请求处理过程：进入业务路由前执行“请求代码”，call_next() 内完成
路由处理，之后执行“响应代码”。后声明的 middleware_2 位于更外层，因此典型
日志顺序是 middleware_2 request -> middleware_1 request -> 路由 ->
middleware_1 response -> middleware_2 response。

本示例还通过 response.headers 添加响应头，注释区展示黑名单和路径拦截思路。
"""

from fastapi import FastAPI,Request
import uvicorn

# 中间件是一个函数 在每个特定路径操作处理之前,以及每个响应之后响应工作


app = FastAPI()


# 声明中间件

# 第二个中间件
@app.middleware('http')
async def middleware_2(request:Request,call_next):
    """外层中间件：只记录请求和响应，不修改响应内容。"""
    # 请求代码块
    print('middleware_2 request')
    # 调用call_next
    response = await call_next(request)
    # 响应代码块
    print('middleware_2 response')
    return response

# 第一个中间件
@app.middleware('http')
async def middleware_1(request:Request,call_next):
    """内层中间件：执行路由后添加自定义响应头。"""
    # 请求代码块
    print('middleware_1 request')
    # 调用call_next
    response = await call_next(request)
    # 响应代码块
    # 写上一个操作所有路径都会做出相应的操作
    response.headers['name'] = 'Tom'

    # 黑名单
    # if request.client.host in ['127.0.0.1',]:
        # return Response(status_code=401,content='Refusing access')
    # 限制访问
    # if request.url.path in ['/docs']:
        # return Response(status_code=401, content='Refusing access')

    print('middleware_1 response')
    return response




@app.get('/user')
async def get_user():
    """演示用户接口，便于观察中间件日志。"""
    print('get_user函数执行')
    return {
        'user':'current_user'
    }

@app.get('/item/{item_id}')
async def get_item(item_id:int):
    """演示带路径参数的接口；item_id 会被校验并转换为 int。"""
    print('get_item函数执行')
    return {
        'item_id':item_id
    }



if __name__ == '__main__':
    uvicorn.run(app)
