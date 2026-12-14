"""
用户模型类
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer,String,func,DateTime
from sqlalchemy.orm import Mapped,mapped_column
from datetime import datetime

class Base(DeclarativeBase):
    pass


class Users(Base):
    __tablename__ = 'users'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    username:Mapped[str] = mapped_column(String(50),nullable=False,unique=True)
    password_hash:Mapped[str] = mapped_column(String(128),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())
    ip_address:Mapped[str] = mapped_column(String(45),default='Unknown')

