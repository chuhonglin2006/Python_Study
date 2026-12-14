"""
认证模块:用户注册,用户登录,获取当前登录用户信息
"""
from fastapi import APIRouter,Depends,Request
from crud.users_crud import user_register,user_logion,user_get_info
from schemas.users import RegisterLogion



# 创建APIRouter实例
user = APIRouter()

'''用户注册接口'''
@user.post('/api/auth/register')
async def register(data:RegisterLogion,request:Request):
    client_ip = request.headers.get("X-Forwarded-For")
    if not client_ip:
        client_ip = request.client.host
    result = await user_register(data.username,data.password,client_ip)
    return result

'''用户登录接口'''
@user.post('/api/auth/login')
async def logion(data:RegisterLogion):
    result = await user_logion(data.username,data.password)
    return result

'''获取当前用户信息接口'''
@user.get('/api/me')
async def get_info(user_info:dict = Depends(user_get_info)):
    return user_info
