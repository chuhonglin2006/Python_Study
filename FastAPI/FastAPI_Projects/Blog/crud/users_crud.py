"""用户接口"""
from sqlalchemy import select
from models.user import Users
from fastapi import HTTPException, status, Header
from tools.password_hash import check_password,password_encryption
from datetime import datetime
from tools.create_token import create_token,decode_token
from database.database_config import async_session


'''用户注册'''
async def user_register(username:str,password:str,ip_address:str = ''):
    """
    1.先查询用户名是否以及存在数据库中
    2.若不存在创建用户
    3.否则返回用户名已注册
    """
    async with async_session() as session:
        stmt = select(Users).where(Users.username == username)
        user_class = await session.execute(stmt)
        user = user_class.scalar_one_or_none()
        if user is  None:
            hash_password = password_encryption(password)
            user = Users(
                username=username,
                password_hash=hash_password,
                created_at=datetime.now(),
                ip_address=ip_address
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
            token = create_token({
                'user_id':user.id,
                'username':user.username
            })
            return {
                'access_token':token,
                'user':{
                    'id':user.id,
                    'username':user.username
                }
            }
        else:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail='用户已存在')


'''用户登录'''
async def user_logion(username:str,password:str):
    """
    1.先查询用户是否存在
    2.若存在检查用户密码
    3.若不存在则返回用户不存在
    4.密码对比错误则返回密码错误
    """
    async with async_session() as session:
        stmt = select(Users).where(Users.username == username)
        user_class = await session.execute(stmt)
        user = user_class.scalar_one_or_none()
        if user is not None:
            result = check_password(password,user.password_hash)
            token = create_token({
                'user_id': user.id,
                'username': user.username
            })
            if result:
                return {
                    'access_token':token,
                    'user':{
                        'id':user.id,
                        'username':user.username
                    }
                }
            else:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail='用户名或密码错误')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='用户不存在')


'''获取当前用户信息'''
async def user_get_info(authorization:str = Header(...)):
    """
    1.获取当前用户token
    2.解码token进行认证
    """
    if not authorization.startswith('Bearer'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='认证头格式错误，应为: Bearer <token>'
        )
    token = authorization.split(' ', 1)[1]
    payload  = decode_token(token)
    username = payload.get('username')
    user_id = payload.get('user_id')
    return {
        'id':user_id,
        'username':username
    }