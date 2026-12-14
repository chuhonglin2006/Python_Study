"""
文章模型类
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import Integer, String, Text, JSON,DateTime,func
from typing import List
from datetime import datetime

class Base(DeclarativeBase):
    pass


class Article(Base):
    __tablename__ = 'articles'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    title:Mapped[str] = mapped_column(String(100),nullable=False)
    content:Mapped[str] = mapped_column(Text,nullable=False)
    tags:Mapped[List] = mapped_column(JSON,default=[])
    author_id:Mapped[int] = mapped_column(Integer,index=True,nullable=False)
    author_name:Mapped[str] = mapped_column(String(100),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())
    updated_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())
    review_status:Mapped[str] = mapped_column(String(20),default='approved')
    review_reason:Mapped[str] = mapped_column(String(200),default='')