from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Article
from typing import Optional, List
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/articles")
def get_articles(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    source: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get articles with pagination, filtering, and search."""
    query = db.query(Article)
    
    # Filter by category
    if category:
        query = query.filter(Article.category == category)
    
    # Filter by source
    if source:
        query = query.filter(Article.source == source)
    
    # Search functionality
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            Article.title.ilike(search_term) | 
            Article.summary.ilike(search_term)
        )
    
    # Order by published date (newest first)
    query = query.order_by(Article.published_at.desc())
    
    # Pagination
    total = query.count()
    articles = query.offset((page - 1) * limit).limit(limit).all()
    
    return {
        "articles": articles,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit
    }

@router.get("/articles/latest")
def get_latest_articles(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get the latest articles."""
    articles = db.query(Article).order_by(Article.published_at.desc()).limit(limit).all()
    return {"articles": articles}

@router.get("/articles/trending")
def get_trending_articles(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get trending articles from the last 24 hours."""
    yesterday = datetime.now() - timedelta(days=1)
    articles = db.query(Article).filter(
        Article.published_at >= yesterday
    ).order_by(Article.published_at.desc()).limit(limit).all()
    return {"articles": articles}

@router.get("/articles/today")
def get_today_articles(
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get articles from today."""
    today = datetime.now().date()
    articles = db.query(Article).filter(
        Article.published_at >= today
    ).order_by(Article.published_at.desc()).limit(limit).all()
    return {"articles": articles}

@router.get("/articles/week")
def get_week_articles(
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db)
):
    """Get articles from the past week."""
    week_ago = datetime.now() - timedelta(days=7)
    articles = db.query(Article).filter(
        Article.published_at >= week_ago
    ).order_by(Article.published_at.desc()).limit(limit).all()
    return {"articles": articles}
