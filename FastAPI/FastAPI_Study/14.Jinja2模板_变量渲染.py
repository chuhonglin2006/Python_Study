"""
Jinja2 模板变量渲染示例。

Jinja2Templates(directory='temp') 从 temp 目录加载 HTML。处理函数通过 context
把查询参数和 books 列表交给模板，模板中的 {{ 变量名 }} 在服务端完成替换。

当前参数 name、password、age 都是查询参数；调用示例：
/index?name=Tom&password=123&age=20
"""

from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
import uvicorn


app = FastAPI()

# 实例化模板     后面放上前端页面代码文件夹
temp = Jinja2Templates(directory='temp')

books = ['a','b','c','d','e']

@app.get('/index')
async def index(request:Request,name:str = 'name',password:str = 'password',age:int = 11):
    """准备模板上下文并返回渲染后的 HTML 页面。"""
    return temp.TemplateResponse(
        name='index.html',  # 模板文件(前端代码文件)
        context={'name':name,
                 'password':password,
                 'age':age,
                 'books':books
                 }, # 上下文对象(嵌入到index的对象)
        request=request
    )



if __name__ == '__main__':
    uvicorn.run(app)
