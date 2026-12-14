"""文章评论接口"""
from database.database_config import async_session
from sqlalchemy import select
from models.user import Users
from models.article import Article
from models.article_comments import ArticleComments
from fastapi import HTTPException,status


'''获取文章评论'''
async def get_all_article_messages(article_id:int):
    """
    1.查询所有文章评论并返回
    """
    async with async_session() as session:
        try:
            stmt = select(ArticleComments).where(ArticleComments.article_id == article_id)
            article_messages_class = await session.execute(stmt)
            article_messages = article_messages_class.scalars().all()
            article_messages_list = []
            for article_message in article_messages:
                stmt_2 = select(Users).where(Users.id == article_message.author_id)
                user_class = await session.execute(stmt_2)
                user = user_class.scalar_one_or_none()
                user_name = user.username if user else '未知用户'
                article_messages_list.append({
                        'id': article_message.id,
                        'author_id': article_message.author_id,
                        'author_name': user_name,
                        'content': article_message.content,
                        'created_at': article_message.created_at
                    })
            return article_messages_list
        except Exception:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='获取评论失败')


'''发表评论'''
async def re_article_message(article_id:int,author_id:int,content:str):
    """
    1.先查询文章是否存在
    2.将评论存入数据库
    """
    async with async_session() as session:
        stmt = select(Article).where(Article.id == article_id)
        article_class = await session.execute(stmt)
        article = article_class.scalar_one_or_none()
        if article:
            user_class = await session.execute(select(Users).where(Users.id == author_id))
            user = user_class.scalar_one_or_none()
            try:
                message = ArticleComments(
                    article_id=article_id,
                    author_id=author_id,
                    content=content
                )
                session.add(message)
                await session.commit()
                await session.refresh(message)
                return {
                    'id':message.id,
                    'content':message.content,
                    'author_name':user.username,
                    'created_at':message.created_at
                }
            except Exception:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='发布失败')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='文章不存在')


'''删除文章评论'''
async def del_article_message(message_id:int,current_user_id:int):
    """
    1.先查询评论是否存在
    2.查询作者是否是评论作者
    3.从数据库中删除该评论
    """
    async with async_session() as session:
        stmt = select(ArticleComments).where(ArticleComments.id == message_id)
        article_message_class = await session.execute(stmt)
        article_message = article_message_class.scalar_one_or_none()
        if article_message:
            if article_message.author_id == current_user_id:
                await session.delete(article_message)
                await session.commit()
                return {
                    'message':'删除成功'
                }
            else:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='权限不足')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='留言不存在')