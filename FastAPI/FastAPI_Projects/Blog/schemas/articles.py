"""发布文章的模型类"""
from pydantic import BaseModel




'''发表文章模型'''
class ReleasedArticle(BaseModel):
    title:str
    content:str
    tags:list[str] = []