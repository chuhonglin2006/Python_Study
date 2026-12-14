"""
SQLAlchemy 2.x 异步数据库连接最小示例。

主要对象之间的关系：
AsyncEngine 管理数据库连接池；async_sessionmaker 创建 AsyncSession；
DeclarativeBase 是所有 ORM 模型类的共同父类。

本例只打开会话并输出成功信息。默认情况下，建立会话并不一定立即与 MySQL 完成
握手，真正断言连接可用通常需要执行一条查询；但仍可用于演示资源生命周期。
"""

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
import asyncio


# 连接 URL 中 mysql+aiomysql 指定使用 MySQL 异步驱动，study 是数据库名。
URL = 'mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4'

# 创建异步引擎；echo=True 会把执行 SQL 打印到日志，生产环境通常关闭。
async_engine = create_async_engine(URL,echo=True)

# 创建 ORM 声明式基类；后续每个模型继承 Base 后即可映射到数据表。
class Base(DeclarativeBase):
    """所有 ORM 模型的声明式父类；本示例暂未定义具体表。"""
    pass

# 创建异步会话工厂

async_session = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,   # 提交后实例不失效
    autoflush=False           # 关闭自动刷新
)

async def connection_db():
    """获取并自动关闭一个 AsyncSession，用于演示连接工厂的使用。"""
    async with async_session() as session:
        print('数据库连接成功')



if __name__ == '__main__':
    asyncio.run(connection_db())
