"""
Pydantic 请求体与字段校验示例。

函数参数 user:User 是 Pydantic 模型，FastAPI 会从 JSON 请求体中读取字段并校验。
Field(default=1, gt=0, lt=120) 约束 age 大于 0 且小于 120；
@field_validator 用于执行自定义校验，例如姓名只能包含字母。

校验失败时 FastAPI 返回 422，并给出字段路径和错误原因。
"""

from fastapi import FastAPI
from pydantic import BaseModel,Field,field_validator
import uvicorn


app = FastAPI()

# 查询参数与路径参数放在URL中并不安全,可以使用请求体参数

# 定义模型类
class User(BaseModel):
    """请求体数据结构；字段注解同时承担类型转换和校验职责。"""
    name:str = 'root' # 可以加上默认值
    age:int = Field(default=1,gt=0,lt=120)  # 类型限制
    # 自定义函数来对字段限制
    @field_validator('name')
    @classmethod
    def name_must_alpha(cls,value):
        """校验 name 是否为纯字母；返回提取后的值或抛出 ValueError。"""
        # 判断value是否为纯字母 如果是则返回否则返回逗号后面的错误信息
        if not value.isalpha():
            raise ValueError('name must be alpha')
        else:
            return value



@app.post('/data')
async def func(user:User):
    """接收已校验的 User 模型并原样返回，教师可借此观察自动序列化。"""
    # 可以直接返回user或者user.xxx
    # 数字类型传入字符串会自动转换,转换失败才会报错
    return user




if __name__ == '__main__':
    uvicorn.run(app)
