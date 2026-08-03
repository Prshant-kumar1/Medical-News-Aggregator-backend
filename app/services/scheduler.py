from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Article, Source
from app.scrapers.medical_news_today import MedicalNewsTodayScraper
from app.scrapers.webmd import WebMDScraper
from app.scrapers.healthline import HealthlineScraper
from app.scrapers.mayo_clinic import MayoClinicScraper
from app.scrapers.nih import NIHScraper
from app.scrapers.harvard_health import HarvardHealthScraper
from app.scrapers.cdc import CDCScraper
from app.scrapers.who import WHOScraper
from app.scrapers.jama import JAMAScraper
from app.scrapers.bmj import BMJScraper
from app.services.categorizer import categorize_article
from app.services.deduplicator import is_duplicate
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create tables
try:
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")
except Exception as e:
    logger.error(f"Failed to create database tables: {e}")

SCRAPERS = [
    MedicalNewsTodayScraper(),
    WebMDScraper(),
    HealthlineScraper(),
    MayoClinicScraper(),
    NIHScraper(),
    HarvardHealthScraper(),
    CDCScraper(),
    WHOScraper(),
    JAMAScraper(),
    BMJScraper()
]

# Validate scrapers on import
for scraper in SCRAPERS:
    try:
        logger.info(f"Initialized scraper: {scraper.source_name}")
    except Exception as e:
        logger.error(f"Failed to initialize scraper {scraper.source_name}: {e}")

scheduler = AsyncIOScheduler()

async def fetch_and_store_articles():
    """Fetch articles from all scrapers and store new ones in database."""
    db = SessionLocal()
    try:
        total_new = 0
        
        for scraper in SCRAPERS:
            logger.info(f"Fetching articles from {scraper.source_name}")
            articles = scraper.fetch_articles()
            
            for article_data in articles:
                try:
                    # Check for duplicates
                    if is_duplicate(db, article_data['article_url'], article_data['title'], article_data['published_at']):
                        continue
                    
                    # Categorize the article
                    category = categorize_article(article_data['title'], article_data['summary'])
                    article_data['category'] = category
                    
                    # Create article object
                    article = Article(**article_data)
                    db.add(article)
                    total_new += 1
                    
                    logger.info(f"Added new article: {article_data['title'][:50]}...")
                    
                except Exception as e:
                    logger.error(f"Error processing article: {e}")
                    continue
        
        db.commit()
        logger.info(f"Total new articles added: {total_new}")
        
    except Exception as e:
        logger.error(f"Error in fetch_and_store_articles: {e}")
        db.rollback()
    finally:
        db.close()

def start_scheduler():
    """Start the APScheduler to fetch articles every 3 minutes."""
    try:
        scheduler.add_job(
            fetch_and_store_articles,
            trigger=IntervalTrigger(minutes=3),
            id='news_fetcher',
            name='Fetch medical news every 3 minutes',
            replace_existing=True
        )
        scheduler.start()
        logger.info("Scheduler started - fetching news every 3 minutes")
    except Exception as e:
        logger.error(f"Failed to start scheduler: {e}")
        raise
