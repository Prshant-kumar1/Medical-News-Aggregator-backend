from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.articles import router as articles_router
from app.routes.categories import router as categories_router
from app.routes.sources import router as sources_router
from app.services.scheduler import start_scheduler, fetch_and_store_articles
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Medical News Aggregator API", version="1.0.0")

# CORS configuration
frontend_url_env = os.getenv("FRONTEND_URL", "http://localhost:3000")
origins = [url.strip() for url in frontend_url_env.split(",") if url.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(articles_router, prefix="/api")
app.include_router(categories_router, prefix="/api")
app.include_router(sources_router, prefix="/api")

@app.on_event("startup")
async def startup_event():
    """Initialize scheduler on startup."""
    logger.info("Starting up application...")
    
    # Test database connection
    try:
        from app.database import engine
        with engine.connect() as conn:
            logger.info("Database connection successful")
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
    
    # Only start scheduler if not in a Render environment (to avoid startup issues)
    # The scheduler can be added later as a separate worker
    if os.getenv("RENDER") != "true":
        try:
            start_scheduler()
            logger.info("Scheduler started successfully")
        except Exception as e:
            logger.error(f"Failed to start scheduler: {e}")
    else:
        logger.info("Running on Render - skipping scheduler startup")
    
    logger.info("Application startup complete")

@app.get("/")
def root():
    return {"message": "Medical News Aggregator API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
