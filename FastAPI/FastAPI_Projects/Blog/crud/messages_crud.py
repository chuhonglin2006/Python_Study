"""留言接口"""
import starlette.status
from sqlalchemy import select
from database.database_config import async_session
from models.messages import Messages
from fastapi import HTTPException,status
from tools.ai_review import ai_moderate



'''获取留言列表'''
async def get_all_messages():
    """
    1.查询所有留言并返回
    """
    async with async_session() as session:
        stmt = select(Messages).where(Messages.review_status == 'approved').order_by(Messages.created_at.desc())
        try:
            messages_class = await session.execute(stmt)
            messages = messages_class.scalars().all()
            return [{
                'id':message.id,
                'nickname':message.nickname,
                'content':message.content,
                'author_id':message.author_id,
                'created_at':message.created_at,
            }for message in messages]
        except Exception:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail='获取留言失败')


'''发布留言'''
async def rel_message(nickname:str,content:str,author_id:int):
    """
    1.确认用户身份
    2.调用AI审核
    3.通过审核发布,未通过不展示
    """
    async with async_session() as session:
        try:
            review_result = await ai_moderate(content, "留言")
            message = Messages(
                nickname=nickname,
                content=content,
                author_id=author_id,
                review_status="approved" if review_result["passed"] else "rejected",
                review_reason=review_result.get("reason", "")
            )
            session.add(message)
            await session.commit()
            await session.refresh(message)
            return {
                'nickname':message.nickname,
                'content':message.content
            }
        except Exception:
            raise HTTPException(status_code=starlette.status.HTTP_500_INTERNAL_SERVER_ERROR,detail='发布失败')


'''删除留言'''
async def del_message(message_id:int,current_user_id:int):
    """
    1.查询留言是否存在
    2.确认用户身份
    3.删除留言
    """
    async with async_session() as session:
        try:
            stmt = select(Messages).where(Messages.id == message_id)
            message_class = await session.execute(stmt)
            message = message_class.scalar_one_or_none()
            if message:
                if message.author_id == current_user_id:
                    await session.delete(message)
                    await session.commit()
                    return {
                        'message':'删除成功'
                    }
                else:
                    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail='权限不足')
            else:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='留言不存在')
        except Exception:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail='删除失败')