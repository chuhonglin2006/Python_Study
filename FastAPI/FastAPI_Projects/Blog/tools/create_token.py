"""生成用户登录时的token"""
from datetime import datetime,timezone,timedelta
from jose import jwt
from fastapi import HTTPException,status
import os
from dotenv import load_dotenv
from pathlib import Path



env_path = Path(__file__).resolve().parent.parent / 'keys.env'
load_dotenv(env_path)
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')
ACCESS_TOKEN_EXPIRE_MINUTES = 60


'''生成token'''
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode,str(SECRET_KEY),algorithm=str(ALGORITHM))


'''解码token'''
def decode_token(token:str):
    try:
        payload = jwt.decode(token,str(SECRET_KEY), algorithms=[ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail='token无效或已过期'
                            )
