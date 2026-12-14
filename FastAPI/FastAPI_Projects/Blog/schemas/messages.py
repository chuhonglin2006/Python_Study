"""留言模型类"""
from pydantic import BaseModel

'''发布留言模型类'''
class Messages(BaseModel):
    nickname:str
    content:str