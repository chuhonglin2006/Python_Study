"""
SQLAlchemy 字段约束与常用属性配置。

本文件声明 User 模型，重点说明：
primary_key 指定主键，unique 禁止重复值，nullable 控制是否允许 NULL，
default 提供插入默认值，comment 写入数据库字段注释，
onupdate 在数据更新时自动生成新值。

default=func.now() 会把当前时间计算交给数据库；onupdate 则用于更新时间字段。
"""

from sqlalchemy import Integer, String,DateTime,func
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column
from datetime import datetime

class Base(DeclarativeBase):
    """所有模型共用的声明式基类。"""
    pass

class User(Base):
    """集中演示主键、唯一、非空、默认值和时间自动更新的用户模型。"""
    __tablename__ = 'user'
    # 主键:primary_key = True，必须有一个主键,唯一约束：unique=True，值不能重复
    id:Mapped[int] = mapped_column(Integer,primary_key=True,unique=True,comment='用户ID')
    # 非空约束:nullable=False，不允许为空
    name:Mapped[str] = mapped_column(String(50),nullable=False,comment='姓名')
    # 默认值：default，插入时不赋值则用默认值
    number:Mapped[str] = mapped_column(String(50),nullable=False,default='None',comment='号码')
    # 时间默认值：用func.now()获取数据库当前时间，不用Python的datetime.now()
    # 数据库表达式作为默认值时，在 INSERT 时计算，而不是模块导入时只计算一次。
    created_at:Mapped[datetime] = mapped_column(DateTime, default=func.now(), comment='创建时间')
    # 自动更新时间：onupdate，数据更新时自动刷新时间
    updated_at:Mapped[datetime] = mapped_column(DateTime, default=func.now(), onupdate=func.now(), comment='更新时间')
