"""
SQLAlchemy 异步删除数据示例。

示例对比两类删除方式：
1. session.get/select 得到 ORM 实体后调用 session.delete()，可触发 ORM 级行为；
2. execute(delete(...).where(...)) 直接批量删除，通常更高效。

删除同样需要 commit()。示例最后会删除 id>3 的记录，范围较宽，运行前应确认
测试库中没有需要保留的数据。
"""

import asyncio
from sqlalchemy import Integer, String,delete,select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column

URL = 'mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4'

async_engine = create_async_engine(URL,echo=True)

async_session = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    """所有 ORM 模型共用的声明式父类。"""
    pass

class User(Base):
    """用于演示删除操作的 user 表模型。"""
    __tablename__ = 'user'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(50))
    number:Mapped[str] = mapped_column(String(50))


async def del_data():
    """先删除 id=6 的单条记录，再批量删除 id>3 的剩余记录。"""
    async with async_session() as session:
        # 先查询后删除
        stmt = select(User).where(User.id == 6)
        data =  await session.execute(stmt)
        user = data.scalar_one_or_none()
        if  user:
            await session.delete(user)
            await session.commit()
            print('删除成功')
        else:
            print('用户不存在')

        # 批量删除
        stmt = delete(User).where(User.id > 3)
        result = await session.execute(stmt)
        await session.commit()
        print(f'{result.rowcount}行被删除')


async def main():
    """执行删除演示并释放连接池资源。"""
    await del_data()
    await async_engine.dispose()


if __name__ == '__main__':
    asyncio.run(main())
