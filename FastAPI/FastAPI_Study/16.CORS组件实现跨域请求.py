"""
FastAPI CORS 跨域中间件示例。

浏览器执行跨域请求前会检查响应中的 CORS 头。CORSMiddleware 统一配置允许的
来源、方法、请求头以及是否携带 Cookie。

安全注意：allow_origins=['*'] 与 allow_credentials=True 的组合在真实浏览器
CORS 规则中通常不能同时使用，生产环境应列出明确的受信来源。教学示例不影响
服务启动，但实际前端跨域时可能被浏览器拒绝。
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn


app = FastAPI()

# 注册 CORS 中间件；这些参数决定浏览器如何判断跨域响应是否可读。
app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],       # 允许的源
    allow_credentials = True,    # 允许携带cookie
    allow_methods = ['*'],       # 允许的请求方法
    allow_headers = ['*']        # 允许的请求头
)

@app.get('/user')
async def get_user():
    """简单跨域测试接口。"""
    return {
        'user':'current_user'
    }


if __name__ == '__main__':
    uvicorn.run(app)
