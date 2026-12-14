import uvicorn
from fastapi import FastAPI
from routers import news, users, favorite,history
from fastapi.middleware.cors import CORSMiddleware
from utils.exception_handlers import register_exception_handlers



# 创建fastapi实例
app = FastAPI()



# 解决跨域中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],       # 允许的源
    allow_credentials = True,    # 允许携带cookie
    allow_methods = ['*'],       # 允许的请求方法
    allow_headers = ['*']        # 允许的请求头
)



register_exception_handlers(app)


# 挂载路由
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(history.router)




# 启动项目
if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)