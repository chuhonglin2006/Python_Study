"""
数据库链接配置
"""
import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
from pathlib import Path

'''获取数据库链接配置'''
env_path = Path(__file__).resolve().parent.parent.parent / 'keys.env'
load_dotenv(env_path)
DATABASE_NAME = os.getenv('DATABASE_NAME')
DATABASE_PORT = os.getenv('DATABASE_PORT')
DATABASE_HOST = os.getenv('DATABASE_HOST')
USER = os.getenv('USER')
PASSWORD = os.getenv('PASSWORD')

'''数据库链接URL'''
DB_URL = f'mysql+aiomysql://{USER}:{PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}?charset=utf8mb4'

'''创建异步引擎'''
async_engine = create_async_engine(
    url = DB_URL,
    echo = False
)

'''异步会话工厂'''
async_session = async_sessionmaker(
    bind = async_engine,
    class_ = AsyncSession,
    autoflush = False,
    expire_on_commit = False
)

