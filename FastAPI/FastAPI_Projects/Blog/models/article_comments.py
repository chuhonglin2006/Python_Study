"""
文章留言模型类
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer,String,DateTime,func,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from datetime import datetime
from models.article import Article
from models.user import Users


class Base(DeclarativeBase):
    pass


class ArticleComments(Base):
    __tablename__ = 'article_comments'
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    article_id:Mapped[int] = mapped_column(Integer,ForeignKey(Article.id),index=True,nullable=False)
    author_id:Mapped[int] = mapped_column(Integer,ForeignKey(Users.id),index=True,nullable=False)
    content:Mapped[str] = mapped_column(String(500),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime,server_default=func.now())