"""
SQLAlchemy 索引配置示例。

__table_args__ 可接收表级约束和索引对象。本文件为 name、number 分别建立单列
索引，并建立 (name, number) 联合索引。

联合索引遵循最左前缀原则：数据库通常能利用 (name, number)，但不能仅凭 number
获得与以 number 开头的索引完全相同的效率。真实项目应依据查询条件组合设计，
避免无意义的重复索引。
"""

from sqlalchemy import Index,String,Integer
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column

URL = 'mysql+aiomysql://root:123456@localhost:3306/study?charset=utf8mb4'

class Base(DeclarativeBase):
    """声明式模型父类。"""
    pass



# 索引定义
class User(Base):
    """演示单字段索引和联合索引定义的 user 表。"""
    __tablename__ = 'user'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name:Mapped[str] = mapped_column(String(50))
    number:Mapped[str] = mapped_column(String(50))

    # 联合索引
    __table_args__ = (
        # 单字段索引
        Index('ix_user_name','name'),
        Index('ix_user_number','number'),
        # 普通联合索引
        Index('ix_name_number','name','number'),
    )


