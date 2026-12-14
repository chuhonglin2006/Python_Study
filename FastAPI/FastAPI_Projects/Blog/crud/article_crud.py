"""文章接口"""
from database.database_config import async_session
from sqlalchemy import select
from models.article import Article
from fastapi import HTTPException,status
from tools.ai_review import ai_moderate

'''获取文章列表'''
async def get_articles():
    """
    1.查询所有文章并返回
    """
    async with async_session() as session:
        try:
            stmt = select(Article).where(Article.review_status == 'approved').order_by(Article.created_at.desc())
            articles_class = await session.execute(stmt)
            articles = articles_class.scalars().all()
            return [{
                'id':article.id,
                'title':article.title,
                'content':article.content,
                'tags':article.tags if article.tags else [],
                'author_id':article.author_id,
                'author_name':article.author_name,
                'created_at':str(article.created_at),
                'updated_at':str(article.updated_at)
                }for article in articles]
        except Exception:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail='获取文章失败')


'''发布文章'''
async def re_article(title:str,content:str,author_id:int,tags:list[str] = None,author_name:str = 'unknown'):
    """
    1.审核文章类容
    2.将文章存入数据库
    """
    async with async_session() as session:
        try:
            review_result = await ai_moderate(f"标题：{title}\n内容：{content}", "文章")
            article = Article(
                title=title,
                content=content,
                tags=tags if tags else [],
                author_id=author_id,
                author_name=author_name,
                review_status="approved" if review_result["passed"] else "rejected",
                review_reason=review_result.get("reason", "")
            )
            session.add(article)
            await session.commit()
            await session.refresh(article)
            return {
                'id':article.id,
                'title':article.title,
                'content':article.content,
                'tags':article.tags,
                'author_id':article.author_id,
                'author_name':article.author_name,
                'created_at':article.created_at,
                'updated_at':article.updated_at,
                'review_status': article.review_status,
                'review_reason': article.review_reason
            }
        except Exception:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,detail='发布文章失败')


'''获取单篇文章'''
async def get_article(article_id:int):
    """
    1.根据传入的文章id获取该文章所有内容
    """
    async with async_session() as session:
        stmt = select(Article).where(Article.id == article_id)
        article_class = await session.execute(stmt)
        article = article_class.scalar_one_or_none()
        if article:
            return {
                'id':article.id,
                'content':article.content,
                'tags':article.tags,
                'author_id':article.author_id,
                'author_name':article.author_name,
                'created_at':article.created_at,
                'updated_at':article.updated_at
            }
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='文章不存在')


'''更新文章 '''
async def update_article(article_id:int,new_title:str,new_content:str,new_tags:list,current_user_id:int):
    """
    1.检查文章是否存在
    2.检查登录用户信息
    3.更新文章并保存到数据库
    """
    async with async_session() as session:
        stmt = select(Article).where(Article.id == article_id)
        article_class = await session.execute(stmt)
        article = article_class.scalar_one_or_none()
        if article:
            if article.author_id == current_user_id:
                article.title = new_title
                article.content = new_content
                article.tags = new_tags if new_tags else []
                await session.commit()
                await session.refresh(article)
                return {
                    'id':article.id,
                    'title':article.title,
                    'content':article.content,
                    'tags':article.tags,
                    'author_id':article.author_id,
                    'author_name':article.author_name,
                    'created_at':article.created_at,
                    'updated_at':article.updated_at
                }
            else:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='只能修改自己的文章')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='文章不存在')


'''删除文章'''
async def delete_article(article_id:int,current_user_id:int):
    """
    1.检查用户
    2.确认用户信息后才能删除文章
    """
    async with async_session() as session:
        stmt = select(Article).where(Article.id == article_id)
        article_class = await session.execute(stmt)
        article = article_class.scalar_one_or_none()
        if article:
            if article.author_id == current_user_id:
                await session.delete(article)
                await session.commit()
                return {
                    'message':'删除成功'
                }
            else:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='权限不足')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='文章不存在')