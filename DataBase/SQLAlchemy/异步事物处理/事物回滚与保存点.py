"""
SQLAlchemy 异步保存点（SAVEPOINT）示例。

外层 session.begin() 开启主事务；session.begin_nested() 在其中创建保存点。
保存点提交后只代表嵌套片段完成，真正写入数据库仍需等待外层事务提交。

本示例先 flush user_1，再在嵌套保存点中添加 user_2。如果 user_2 操作失败，
save_point.rollback() 只撤销保存点之后的操作，user_1 仍可随外层事务提交。
"""

import asyncio
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine,AsyncSession
from sqlalchemy import Integer, String, Column
from sqlalchemy.orm import DeclarativeBase, Mapped

# URL
URL = 'mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4'

# 创建异步引擎
async_engine = create_async_engine(URL,echo=True)

# 创建异步工厂
async_session = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

# ORM基类
class Base(DeclarativeBase):
    """ORM 声明式基类。"""
    pass

# 定义数据模型
class User(Base):
    """演示保存点回滚范围的用户表模型。"""
    __tablename__ = 'user'
    # 定义表字段
    id:Mapped[int] = Column(Integer,primary_key=True)
    name:Mapped[str] = Column(String(10),nullable=False)
    number:Mapped[str] = Column(String(50),nullable=False)


async def add_user():
    """在主事务中创建一个用户，并用保存点隔离第二个插入操作。"""
    async with async_session() as session:
        async with session.begin():
            # 新增用户1
            user_1 = User(id=10,name='Ail',number='0978905')
            session.add(user_1)
            # flush只是把数据刷新到数据库,没有提交事物
            await session.flush()
            # 创建保存点
            save_point = await session.begin_nested()
            try:
                # 新增用户2
                user_2 = User(id=9,name='Oil',number='0978315')
                session.add(user_2)
                await session.flush()
                await save_point.commit()
                print('添加成功')
            except Exception:
                # 回滚到保存点(用户1的操作不受到影响)
                await save_point.rollback()
                print('事物已回滚')


async def main():
    """执行保存点演示并释放数据库连接。"""
    await add_user()
    await async_engine.dispose()

if __name__ == '__main__':
    asyncio.run(main())
