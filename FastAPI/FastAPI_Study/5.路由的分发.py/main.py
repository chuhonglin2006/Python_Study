"""
APIRouter 路由分发的主应用。

app_1 与 app_2 分别在独立模块中定义 APIRouter。主应用通过 include_router()
把它们挂载到不同前缀下，最终形成 /app_1/get、/app_2/get 等 URL。

这种结构适合按业务模块拆分接口，同时保持 main.py 负责应用装配的职责。
"""

from fastapi import FastAPI
import uvicorn
# 导入其他软件包里面定义的路由
from app_1.app_1 import app_1
from app_2.app_2 import app_2


app = FastAPI()

# 加入路由；prefix 统一添加 URL 前缀，tags 在接口文档中负责分组。
app.include_router(app_1,prefix='/app_1',tags=['app_1文件接口'])
app.include_router(app_2,prefix='/app_2',tags=['app_2文件接口'])


if __name__ == '__main__':
    uvicorn.run(app)
