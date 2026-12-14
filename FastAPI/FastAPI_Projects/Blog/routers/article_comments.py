"""
文章评论模块:获取文章评论列表,发表文章评论,删除文章评论
"""
from fastapi import APIRouter,Depends
from crud.article_comments_crud import get_all_article_messages,re_article_message,del_article_message
from crud.users_crud import user_get_info
from schemas.article_messages import ArticleMessages


article_messages = APIRouter()


'''获取文章评论接口'''
@article_messages.get('/api/articles/{article_id}/comments')
async def get_article_messages(article_id:int):
    result = await get_all_article_messages(article_id)
    return result


'''发布文章评论接口'''
@article_messages.post('/api/articles/{article_id}/comments')
async def release_article_message(article_id: int,data:ArticleMessages,user:dict = Depends(user_get_info)):
    result = await re_article_message(article_id,user['id'],data.content)
    return result


'''删除文章评论接口'''
@article_messages.delete('/api/articles/comments/{comment_id}')
async def delete_article_message(comment_id: int,user:dict = Depends(user_get_info)):
    result = await del_article_message(comment_id,user['id'])
    return result