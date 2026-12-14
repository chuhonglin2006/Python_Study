"""留言评论接口"""
from fastapi import HTTPException,status
from sqlalchemy import select
from database.database_config import async_session
from models.message_comments import MessageComments
from models.user import Users



'''获取留言评论'''
async def get_all_message_comments(message_id:int):
    """
    1.查询所有留言评论并返回
    """
    async with async_session() as session:
        try:
            stmt = select(MessageComments).where(MessageComments.message_id == message_id)
            comments_class = await session.execute(stmt)
            comments = comments_class.scalars().all()
            comments_list = []
            for comment in comments:
                author_name_class = await session.execute(select(Users.username).where(Users.id == comment.author_id))
                user = author_name_class.scalar_one_or_none()
                author_name = user if user else '未知用户'
                comments_list.append({
                    'id': comment.id,
                    'message_id': comment.message_id,
                    'author_id': comment.author_id,
                    'author_name': author_name,
                    'content': comment.content,
                    'created_at': comment.created_at
                })
            return comments_list
        except Exception:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='获取评论失败')


'''发布留言'''
async def rel_message_comment(message_id:int,content:str,current_user_id:int):
    """
    1.获取用户信息
    2.将留言存入数据库
    """
    async with async_session() as session:
        stmt = select(Users).where(Users.id == current_user_id)
        user_class = await session.execute(stmt)
        user = user_class.scalar_one_or_none()
        if user:
            try:
                comment = MessageComments(
                    content=content,
                    author_id=current_user_id,
                    message_id=message_id
                )
                session.add(comment)
                await session.commit()
                await session.refresh(comment)
                return {
                    'id': comment.id,
                    'message_id': comment.message_id,
                    'author_id': comment.author_id,
                    'author_name': user.username,
                    'content': comment.content,
                    'created_at': comment.created_at
                }
            except Exception:
                raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail='发布失败')
        else:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='用户不存在')


'''删除留言评论'''
async def del_message_comment(comment_id:int,current_user_id:int):
    """
    1.查询评论是否存在
    2.确认用户身份
    3。删除评论
    """
    async with async_session() as session:
        stmt = select(MessageComments).where(MessageComments.id == comment_id)
        comment_class = await session.execute(stmt)
        comment = comment_class.scalar_one_or_none()
        if comment:
            if comment.author_id == current_user_id:
                await session.delete(comment)
                await session.commit()
            else:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='权限不足')
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='评论不存在')