from pydantic import BaseModel


class User(BaseModel):
    id:int
    name:str
    create_time:str


user = User(
    id=1,
    name='lily',
    create_time='1970-01-01T00:00:00'
)

# 序列化

# 转为字典
user_dict = user.model_dump()
print(repr(user_dict))

# 转为JSON字符串
user_json = user.model_dump_json()
print(repr(user_json))

# 序列化时排除指定字段
user_dict_2 = user.model_dump(exclude={'id'})
print(user_dict_2)

# 只包含指定字段
user_dict_3 = user.model_dump(include={'id','name'})
print(user_dict_3)



print('-'*50)



# 反序列化

# 从字典创建模型
user_data = user_dict
user_2 = User.model_validate(user_data)
print(user_2)

# 从JSON字符串中创建
user_json = user_json
user_3 = User.model_validate_json(user_json)
print(user_3)