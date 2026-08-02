from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.articles import router as articles_router
from app.routes.categories import router as categories_router
from app.routes.sources import router as sources_router
from app.services.scheduler import start_scheduler, fetch_and_store_articles
import os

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
    start_scheduler()
    # Run initial fetch
    await fetch_and_store_articles()

@app.get("/")
def root():
    return {"message": "Medical News Aggregator API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
