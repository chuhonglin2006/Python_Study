from pydantic import BaseModel


class User(BaseModel):
    id:int
    name:str
    age:int

class Order(BaseModel):
    email:str
    infer:User


user = Order(
    email='11111@temo.com',
    infer=User(id=1,name='mike',age=18)
)

print(user.infer)
print(user.email)