"""
文章模块:获取文章列表,获取文章列表,发布文章,获取单篇文章详情,更新文章,删除文章,点赞 / 取消点赞
"""
from fastapi import APIRouter,Depends
from crud.article_crud import get_articles,re_article,update_article,get_article,delete_article
from schemas.articles import ReleasedArticle
from crud.users_crud import user_get_info



articles = APIRouter()


'''获取文章接口'''
@articles.get('/api/articles')
async def get_all_articles():
    result = await get_articles()
    return result


'''发布文章接口'''
@articles.post('/api/articles')
async def release_article(data:ReleasedArticle,user = Depends(user_get_info)):
    result = await re_article(data.title,
                            data.content,
                            user['id'],data.tags,
                            user['username'])
    return result


'''获取单篇文章'''
@articles.get('/api/articles/{article_id}')
async def get_one_article(article_id:int):
    result = await get_article(article_id)
    return result


'''更新文章接口'''
@articles.put('/api/articles/{article_id}')
async def change_article(article_id: int,data:ReleasedArticle,user:dict = Depends(user_get_info)):
    result = await update_article(article_id,
                                data.title,
                                data.content,
                                data.tags if hasattr(data, 'tags') else [],
                                user['id'])
    return result


'''删除文章接口'''
@articles.delete('/api/articles/{article_id}')
async def del_article(article_id: int,user:dict = Depends(user_get_info)):
    result = await delete_article(article_id,user['id'])
    return result