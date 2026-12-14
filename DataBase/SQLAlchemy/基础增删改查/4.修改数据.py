"""
SQLAlchemy 异步更新数据示例。

两种更新方式各有用途：
1. 先 select 出 ORM 对象，再修改属性，适合需要读取和业务判断的场景；
2. 直接 execute(update(...))，适合一条 SQL 批量更新，避免逐行加载。

两种方式都需要 commit() 才会持久化。rowcount 表示本次 UPDATE 实际影响的记录数。
"""

from sqlalchemy import Integer,String,update,select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column
import asyncio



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
    """用于演示更新操作的 user 表模型。"""
    __tablename__ = 'user'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(50))
    number:Mapped[str] = mapped_column(String(50))


async def modification_data():
    """先修改 id=1 的单条记录，再批量更新 id>5 的记录。"""
    async with async_session() as session:
        # 先查询后修改(适合复杂逻辑)
        stmt = select(User).where(User.id == 1)
        data = await session.execute(stmt)
        user = data.scalar_one_or_none()
        if user:
            # 直接修改实例属性
            user.number = '011111'
            await session.commit()
            print('修改成功')
        else:
            print('用户不存在')

        # 批量修改
        stmt = update(User).where(User.id > 5).values(number='0999999')
        result = await session.execute(stmt)
        await session.commit()
        print(f'{result.rowcount}行被修改')



async def main():
    """执行更新演示并释放异步引擎。"""
    await modification_data()
    await async_engine.dispose()


if __name__ == '__main__':
    asyncio.run(main())
