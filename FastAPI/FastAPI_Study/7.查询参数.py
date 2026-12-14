"""
FastAPI 查询参数示例。

处理函数中不属于路径参数的普通参数会从 URL 查询字符串读取，例如：
/job?name=Tom&education=本科。带默认值 None 的参数是可选的。

Union[str, None] 与 Optional[str] 在这里含义相同，都表示字符串或 None。
"""

from fastapi import FastAPI
from typing import Union,Optional
import uvicorn


app = FastAPI()



# 查询参数
@app.get('/job')
# 可以加入默认值 这样可以不填
# 使用typing中的Union可以对类型进行多种类型的注解 Optional[str]等价于Union[str,None]
async def func(name,education:Union[str,None] = None,experience:Optional[str] = None):
    """汇总查询参数；name 没有默认值，因此调用时必须提供。"""
    # 基于name education experience三个参数进行查询
    return {
        'name':name,
        'education':education,
        'experience':experience
    }



if __name__ == '__main__':
    uvicorn.run(app)
