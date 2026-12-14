"""
评论模型类
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import Integer, String,DateTime,func
from datetime import datetime


class Base(DeclarativeBase):
    pass

class Messages(Base):
    __tablename__ = 'messages'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    nickname:Mapped[str] = mapped_column(String(50),nullable=False)
    content:Mapped[str] = mapped_column(String(200),nullable=False)
    author_id:Mapped[int] = mapped_column(Integer,index=True)
    created_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())
    review_status:Mapped[str] = mapped_column(String(20),default='approved')
    review_reason:Mapped[str] = mapped_column(String(200),default='')