from sqlalchemy.orm import Session
from app.models import Article
from difflib import SequenceMatcher
from typing import Optional
import logging

logger = logging.getLogger(__name__)

def is_duplicate(db: Session, article_url: str, title: str, published_at) -> bool:
    """
    Check if an article is a duplicate based on:
    1. Exact URL match
    2. Title similarity (above 0.85 threshold)
    3. Same publication date + similar title
    """
    # Check exact URL match
    existing_by_url = db.query(Article).filter(Article.article_url == article_url).first()
    if existing_by_url:
        logger.info(f"Duplicate found by URL: {article_url}")
        return True
    
    # Check title similarity
    all_articles = db.query(Article).all()
    for existing in all_articles:
        similarity = SequenceMatcher(None, title.lower(), existing.title.lower()).ratio()
        if similarity > 0.85:
            logger.info(f"Duplicate found by title similarity: {title} vs {existing.title}")
            return True
    
    # Check same publication date + similar title
    if published_at:
        same_date_articles = db.query(Article).filter(
            Article.published_at == published_at
        ).all()
        for existing in same_date_articles:
            similarity = SequenceMatcher(None, title.lower(), existing.title.lower()).ratio()
            if similarity > 0.75:
                logger.info(f"Duplicate found by date + title: {title}")
                return True
    
    return False
