from typing import List,Dict,Optional
from pydantic import BaseModel,PositiveInt,EmailStr,HttpUrl,Field


# 常用内置类型
class User(BaseModel):
    id:PositiveInt # 正整数
    email:EmailStr # 邮箱格式
    website:HttpUrl # URL格式
    tags:List[str] # 列表字符串
    metadata:Dict[str,str] # 字典
    xxx:Optional[str] = None # 可选字段默认None



# 字段约束与元数据
class Product(BaseModel):
    name:str = Field(
        min_length=1,   # 最短
        max_length=100,  # 最长
        description='产品名称' # 描述
    )
    price:float = Field(
        gt=0,    # 最小
        le=10000,# 最大
        description='价格'
    )
