from pydantic import BaseModel,field_validator

class User(BaseModel):
    name:str
    age:int

    # 定义一个限制函数 并且使用field_validator和classmethod来修饰
    @field_validator('name')
    @classmethod
    def name_must_alpha(cls, value):
        # 判断value是否为纯字母 如果是则返回否则返回逗号后面的错误信息
        if not value.isalpha():
            raise ValueError('name must be alpha')
        else:
            return value

user_1 = User(
    name='a',
    age=1
)
print(user_1.name)
print(user_1.age)