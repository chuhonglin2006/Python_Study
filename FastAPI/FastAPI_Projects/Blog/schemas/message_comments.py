"""发布留言评论模型"""
from pydantic import BaseModel

class MessageComment(BaseModel):
    content:str