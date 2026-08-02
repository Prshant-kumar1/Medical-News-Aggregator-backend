from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Article

router = APIRouter()

@router.get("/articles/sources")
def get_sources(db: Session = Depends(get_db)):
    """Get all unique news sources with article counts."""
    sources = db.query(Article.source).distinct().all()
    
    source_counts = {}
    for (source,) in sources:
        count = db.query(Article).filter(Article.source == source).count()
        source_counts[source] = count
    
    return {
        "sources": [
            {"name": source, "count": source_counts.get(source, 0)}
            for source in sorted(source_counts.keys())
        ]
    }
