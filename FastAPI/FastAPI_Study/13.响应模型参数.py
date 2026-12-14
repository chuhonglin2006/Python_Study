"""
Pydantic 响应模型与字段筛选示例。

UserIn 描述注册请求体，UserOut 描述允许返回的字段；response_model=UserOut
会过滤掉 password，避免敏感字段意外泄露。Item 示例进一步演示如何排除未设置值、
默认值或 None 字段。

注意：tags: List[str] = [] 在 Pydantic v2 中会按每个实例复制默认值，但业务中
仍推荐使用 Field(default_factory=list)，使可变默认值的意图更明确。
"""

from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
from typing import Union, List
import uvicorn


app = FastAPI()


class UserIn(BaseModel):
    """注册接口允许接收的输入字段；密码只进不出。"""
    username:str
    password:str
    email:EmailStr
    full_name:Union[str,None] = None

class UserOut(BaseModel):
    """注册接口允许返回的字段；不包含 password。"""
    username:str
    email:EmailStr
    full_name:Union[str,None] = None

# 输入的userin信息使用userout检测 返回userout的数据模型
@app.post('/user',response_model=UserOut)
async def register(user:UserIn):
    """接收输入模型，并通过 response_model 序列化为输出模型。"""
    return user




class Item(BaseModel):
    """商品响应模型；默认字段用于演示排除策略。"""
    name:str
    description:Union[str,None] = None
    price:float
    tax:float = 10.5
    tags:List[str] = []

items = {
    'a':{'name':'a','price':1},
    'b':{'name':'b','price':2,'tax':2},
    'c':{'name':'c','price':3,'tags':['c','3']}
}

# response_model_exclude_unset可以排除没有设置值的数据
# response_model_exclude_defaults可以排除带有默认值的
# response_model_exclude_none可以排除结果为None的值
# response_model_include后面接一个字典,只返回包含在字典中的字段
# response_model_exclude后面接一个字典,排除字典中的值
@app.get('/items/{items_name}',response_model=Item,response_model_exclude_unset=True)
async def func(items_name:str):
    """按名称查找字典中的商品；不存在时 FastAPI 会暴露 KeyError 为 500。"""
    return items[items_name]


if __name__ == '__main__':
    uvicorn.run(app)
