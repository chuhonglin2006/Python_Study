"""
路径操作装饰器的文档参数示例。

这些参数不会改变业务逻辑，而是写入 OpenAPI 接口文档：
tags 用于分组，summary/description 说明接口用途，
response_description 描述响应，deprecated=True 表示接口已弃用。
"""

from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.post('/post',
        tags=['这是接口文档的名称'],  # 接口文档里面的名称
        summary='这是接口文档的总结',  # 接口的总结内容
        description='这是接口文档的详情', # 接口文档详情
        response_description='这是响应的文档', #  响应文档
        deprecated=False, # 废弃接口文档
        )
async def func_post():
    """业务处理函数；其文档元数据来自上面的装饰器参数。"""
    return {'post方法'}


if __name__ == '__main__':
    uvicorn.run(app)
