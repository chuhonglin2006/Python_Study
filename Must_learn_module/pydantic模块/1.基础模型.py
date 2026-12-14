from pydantic import BaseModel,ValidationError

class User(BaseModel):
    id:int
    name:str
    age:int

user = User(
    id=1,
    name='lily',
    age=18
)
print(user)

# 类型自动转换
user_2 = User(
    id='2',
    name='mike',
    age='12'
)
print(repr(user_2))

# 当输入数据不符合要求时，Pydantic 会抛出ValidationError异常，包含详细的错误信息
try:
    user_3 = User(
        id='dad',
        name='sam',
        age=18
    )
except ValidationError as e:
    print(e)