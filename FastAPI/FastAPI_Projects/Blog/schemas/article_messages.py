"""文章留言模型类"""
from pydantic import BaseModel

class ArticleMessages(BaseModel):
    content:str