"""
FastAPI 路径参数与类型转换示例。

路由中的 {num} 是占位符，函数参数 num:int 会与它同名绑定。请求到达时 FastAPI
负责把字符串转换成 int；转换失败会自动返回 422 校验错误，不会进入函数体。

路由按注册顺序匹配。声明固定路径与动态路径共存时，应把更具体的固定路径放在
动态路径之前。
"""

from fastapi import FastAPI
import uvicorn


app = FastAPI()



# 路径参数  必须要放到函数的参数里面
# 在路径上传的任何参数都是字符串 可以在函数参数后面进行类型注解来更改类型
# 路径匹配是从上往下
@app.get('/user/{num}')
async def func(num:int):
    """接收已经转换为 int 的路径参数，并把它包装成 JSON 响应。"""
    print(f'{num}:类型:{type(num)}')
    return {
        'user_id':num
    }



if __name__ == '__main__':
    uvicorn.run(app)
