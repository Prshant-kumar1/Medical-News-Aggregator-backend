from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    summary = Column(Text)
    image_url = Column(String)
    source = Column(String, nullable=False, index=True)
    source_url = Column(String)
    article_url = Column(String, nullable=False, unique=True)
    author = Column(String)
    category = Column(String, nullable=False, index=True)
    published_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    tags = Column(Text)  # Store as JSON string for SQLite compatibility

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    slug = Column(String, nullable=False, unique=True)
    description = Column(Text)

class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    url = Column(String, nullable=False)
    rss_url = Column(String)
    scraper_type = Column(String, default="rss")
    active = Column(Integer, default=1)
