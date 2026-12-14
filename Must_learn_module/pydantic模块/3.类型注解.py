from pydantic import BaseModel,Field
from typing import Annotated



# 使用Annotated+Field来进行类型的定义
Name = Annotated[str,Field(min_length=1,max_length=10)]
Price = Annotated[float,Field(gt=0.01,lt=1000)]



class Product(BaseModel):
    name:Name
    price:Price

p_1 = Product(name='water',price=2)
print(p_1)