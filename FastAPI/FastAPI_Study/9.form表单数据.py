"""
HTML 表单数据接收示例。

Form() 告诉 FastAPI 从 application/x-www-form-urlencoded 或 multipart/form-data
请求体中读取字段。若请求实际发送 JSON，应改用 Pydantic 模型而不是 Form。

注意：示例会把密码打印到服务器控制台，仅用于教学；真实系统不得记录明文密码。
"""

from fastapi import FastAPI,Form
import uvicorn


app = FastAPI()

@app.post('/login')
async def func(username:str = Form(),
                password:str = Form()
                ):
    """读取表单中的用户名和密码，仅返回用户名，避免在响应中泄露密码。"""
    print(f'username:{username},password:{password}')
    return {
        'username':username
    }




if __name__ == '__main__':
    uvicorn.run(app)
