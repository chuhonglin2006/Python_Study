"""
通过 StaticFiles 提供静态资源。

mount('/statics', StaticFiles(directory='static')) 会把本地 static 目录映射到
URL 前缀 /statics，例如 static/common.css 可通过 /statics/common.css 访问。

directory 是相对于启动进程工作目录的路径，不一定相对于本文件；建议在项目根
目录启动服务，或使用绝对路径/Path(__file__) 明确目录位置。
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn


app = FastAPI()

# 第一个参数是 URL 前缀，directory 是服务器上的实际目录名称。
app.mount('/statics',StaticFiles(directory='static'))





if __name__ == '__main__':
    uvicorn.run(app)
