"""
SQLAlchemy 异步查询示例。

展示了五种常见查询方式：
1. select(User) 查询完整 ORM 实体；
2. where() 添加条件；
3. session.get() 按主键快速读取；
4. select(User.name, User.number) 只查指定列；
5. mappings() 把结果行转成便于按字段名访问的字典。

学习提示：对实体执行 session.execute(select(User)) 后，应使用 scalars().all()
取得 User 对象；直接 all() 得到的是 Row 包装。因此第二段查询更适合改成
`(await session.execute(stmt)).scalars().all()`。
"""

from sqlalchemy import Integer,String,select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column
import asyncio



URL = 'mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4'

async_engine = create_async_engine(URL,echo=True)

async_session = async_sessionmaker(
    bind=async_engine,
    autoflush=False,
    expire_on_commit=False,
    class_=AsyncSession
)



class Base(DeclarativeBase):
    """所有 ORM 模型共用的声明式父类。"""
    pass

class User(Base):
    """用于映射 user 表的查询模型。"""
    __tablename__ = 'user'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(50))
    number:Mapped[str] = mapped_column(String(50))


async def inquire_data():
    """依次执行全量、条件、主键和指定字段查询。"""
    async with async_session() as session:
        # 查询所有数据
        stmt = select(User)
        all_data = (await session.scalars(stmt)).all()
        for user in all_data:
            print(f'id:{user.id},name:{user.name},number:{user.number}')

        # 条件查询(大于/小于/不等于/等于/like模糊匹配/in查询/is (not) nul/and(and_)/or)
        stmt = select(User).where(User.id > 1)
        all_data = (await session.execute(stmt)).all()
        for user in all_data:
            print(f'id:{user.id},name:{user.name},number:{user.number}')

        # 主键查询
        user = await session.get(User,1)
        if user:
            print(f'id:{user.id},name:{user.name},number:{user.number}')
        else:
            print('用户不存在')

        # 按指定字段查询
        stmt = select(User.name,User.number)
        all_data = (await session.execute(stmt))
        result = all_data.mappings().all()
        print(result)



async def main():
    """运行查询演示并释放数据库连接池。"""
    await inquire_data()
    await async_engine.dispose()

if __name__ == '__main__':
    asyncio.run(main())
