"""主文件"""
from fastapi import FastAPI
import uvicorn
from routers.authentication import user
from routers.articles import articles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from routers.article_comments import article_messages
from routers.messages import messages
from routers.message_comments import message_comments


app = FastAPI()

'''添加中间件'''
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


'''挂载前端页面'''
@app.get("/", include_in_schema=False)
async def read_index():
    return FileResponse("static/index.html")




'''加入路由'''
app.include_router(user)
app.include_router(articles)
app.include_router(article_messages)
app.include_router(messages)
app.include_router(message_comments)




if __name__ == '__main__':
    uvicorn.run(app,host='0.0.0.0',port=8000)