"""
留言评论模型类
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import String,Integer,func,DateTime,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from datetime import datetime
from models.messages import Messages
from models.user import Users


class Base(DeclarativeBase):
    pass

class MessageComments(Base):
    __tablename__ = 'message_comments'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    message_id:Mapped[int] = mapped_column(Integer,ForeignKey(Messages.id),index=True,nullable=False)
    author_id:Mapped[int] = mapped_column(Integer,ForeignKey(Users.id),index=True,nullable=False)
    content:Mapped[str] = mapped_column(String(500),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())