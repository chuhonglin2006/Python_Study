"""用户路由的模型类"""
from pydantic import BaseModel



'''用户登录/注册模型类'''
class RegisterLogion(BaseModel):
    username:str
    password:str