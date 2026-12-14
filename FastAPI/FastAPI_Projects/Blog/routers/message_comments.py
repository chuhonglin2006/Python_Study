"""
留言评论模块:获取留言评论列表,发表留言评论,删除留言评论
"""
from fastapi import APIRouter,Depends
from crud.message_comments_crud import get_all_message_comments,rel_message_comment,del_message_comment
from schemas.message_comments import MessageComment
from crud.users_crud import user_get_info


message_comments = APIRouter()



'''获取留言评论接口'''
@message_comments.get('/api/messages/{message_id}/comments')
async def get_message_comments(message_id:int):
    result = await get_all_message_comments(message_id)
    return result


'''发布留言评论接口'''
@message_comments.post('/api/messages/{message_id}/comments')
async def release_message_comment(message_id:int,data:MessageComment,user = Depends(user_get_info)):
    result = await rel_message_comment(message_id,data.content,user['id'])
    return result


'''删除留言评论接口'''
@message_comments.delete('/api/messages/comments/{comment_id}')
async def delete_message_comment(comment_id:int,user = Depends(user_get_info)):
    result = await del_message_comment(comment_id,user['id'])
    return result