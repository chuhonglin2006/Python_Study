"""
SQLAlchemy ORM 与 Core 两种新增数据方式。

函数依次演示：
1. session.add() 插入单条 ORM 对象；
2. session.add_all() 批量加入多个 ORM 对象；
3. session.execute(insert(User).values(...)) 直接执行 Core 风格批量插入。

每次 commit 都会持久化当前事务。示例使用固定主键，因此重复运行会触发主键冲突；
学习时可在每次执行前清理测试表，或把 id 改为自增且不再手工赋值。
"""

import asyncio
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine,AsyncSession
from sqlalchemy import Integer, String,insert
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column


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
    """所有 ORM 模型共用的声明式父类。"""
    pass

# 定义数据模型
class User(Base):
    """映射 MySQL 中 user 表的最小用户模型。"""
    __tablename__ = 'user'
    # 定义表字段
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(10),nullable=False)
    number:Mapped[str] = mapped_column(String(50),nullable=False)


async def add_user():
    """按“单条、ORM 批量、Core 批量”三种方式写入示例数据。"""
    async with async_session() as session:
        # 单条插入
        new_user = User(
            id = 1,
            name = 'Marry',
            number = '12478980980'
        )
        session.add(new_user)
        await session.commit()
        print('添加成功')

        # 批量插入
        user_list = [
            User(id=4,name='tom',number='03874689'),
            User(id=5,name='mike',number='03874289'),
            User(id=6,name='lily',number='038744689'),
        ]
        session.add_all(user_list)
        await session.commit()
        print('添加成功')

        # 超高性能批量插入(Core语法)
        # 字典列表,无需创建实例
        data = [
            {'id':4,'name':'Tom','number':'09784311'},
            {'id':5,'name':'Nick','number':'42255311'},
            {'id':6,'name':'Query','number':'23584311'},
            {'id':7,'name':'kimi','number':'87674311'}
        ]
        await session.execute(insert(User).values(data))
        await session.commit()
        print('插入成功')




# 先执行添加，再显式关闭引擎
async def main():
    """执行新增流程，并在最后释放引擎管理的全部连接。"""
    await add_user()
    # 显式关闭引擎，释放所有连接
    await async_engine.dispose()

if __name__ == '__main__':
    asyncio.run(main())
