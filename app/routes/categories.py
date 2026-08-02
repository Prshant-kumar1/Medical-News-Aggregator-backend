from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Article
from app.services.categorizer import get_all_categories

router = APIRouter()

@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    """Get all available categories with article counts."""
    categories = get_all_categories()
    
    category_counts = {}
    for category in categories:
        count = db.query(Article).filter(Article.category == category).count()
        category_counts[category] = count
    
    return {
        "categories": [
            {"name": cat, "count": category_counts.get(cat, 0)}
            for cat in categories
        ]
    }

@router.get("/categories/{category_name}/articles")
def get_articles_by_category(
    category_name: str,
    page: int = 1,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get articles for a specific category."""
    articles = db.query(Article).filter(
        Article.category == category_name
    ).order_by(Article.published_at.desc()).offset((page - 1) * limit).limit(limit).all()
    
    total = db.query(Article).filter(Article.category == category_name).count()
    
    return {
        "articles": articles,
        "category": category_name,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit if total else 0,
    }
