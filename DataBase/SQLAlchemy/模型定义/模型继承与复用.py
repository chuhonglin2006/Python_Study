"""
声明式模型继承与公共字段复用。

Base 设置 __abstract__ = True，因此它只提供 id/name/number 等公共字段，
本身不会创建数据表。User 和 Book 继承 Base 后自动获得这些列，并可追加自己的列。

文件末尾通过 User.__mapper__.columns 观察继承后的最终字段集合。
"""

from sqlalchemy import String,Integer
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column


class Base(DeclarativeBase):
    """不会生成表的抽象父类，用于集中定义通用列。"""
    # 抽象基类,不会生成表
    __abstract__ = True
    # 所有表通用字段
    id:Mapped[int] = mapped_column(Integer,primary_key=True,comment='用户ID')
    name:Mapped[str] = mapped_column(String(50),comment='姓名')
    number:Mapped[str] = mapped_column(String(50),comment='号码')


# 继承通用基类，自动拥有id等字段
class User(Base):
    """继承公共字段并增加唯一邮箱列。"""
    __tablename__ = 'user'
    # 可以添加这个表独有字段
    email:Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

class Book(Base):
    """继承公共字段并增加 user_id 列，示意第二张业务表。"""
    __tablename__ = 'book'
    user_id:Mapped[int] = mapped_column(Integer)

# __mapper__.columns 反映 SQLAlchemy 最终映射后的列集合，包括从 Base 继承的列。
print("User模型字段：", [k for k in User.__mapper__.columns.keys()])
print("Book模型字段：", [k for k in Book.__mapper__.columns.keys()])
