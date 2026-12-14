from fastapi import Depends, Header, HTTPException,status
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_config import get_db
from crud import users





async def get_current_user(authorization:str = Header(...),db:AsyncSession = Depends(get_db)):
    token = authorization.replace('Bearer','')
    user = await users.get_user_by_token(db, token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='无效或已过期的令牌')
    return user