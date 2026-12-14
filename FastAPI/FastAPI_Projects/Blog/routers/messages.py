"""
留言模块:获取留言列表,发布留言,删除留言
"""
from fastapi import APIRouter,Depends
from crud.messages_crud import get_all_messages,rel_message,del_message
from schemas.messages import Messages
from crud.users_crud import user_get_info




messages = APIRouter()


'''获取留言接口'''
@messages.get('/api/messages')
async def get_messages():
    result = await get_all_messages()
    return result


'''发布留言接口'''
@messages.post('/api/messages')
async def release_message(data:Messages,user = Depends(user_get_info)):
    result = await rel_message(data.nickname,data.content,user['id'])
    return result


'''删除留言接口'''
@messages.delete('/api/messages/{message_id}')
async def delete_message(message_id:int,user = Depends(user_get_info)):
    result = await del_message(message_id,user['id'])
    return result