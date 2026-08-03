# Medical News Aggregator - Backend

A FastAPI backend service that aggregates medical news from multiple trusted sources and provides a RESTful API for the frontend.

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL (production) / SQLite (development)
- **ORM**: SQLAlchemy
- **Scheduler**: APScheduler
- **Scraping**: BeautifulSoup4, requests, feedparser
- **Containerization**: Docker

## Features

- 🔄 Automated news scraping from 10+ medical sources
- 📰 Real-time article aggregation
- 🗂️ Automatic article categorization
- 🔍 Duplicate detection and deduplication
- 📅 Scheduled fetching every 3 minutes
- 🏥 Trusted medical sources (NIH, CDC, WHO, Mayo Clinic, etc.)
- 🚀 RESTful API with comprehensive endpoints
- 🏥 Health check endpoints
- 🌐 CORS support for frontend integration

## Supported News Sources

- Medical News Today
- WebMD
- Healthline
- Mayo Clinic
- NIH (National Institutes of Health)
- Harvard Health
- CDC (Centers for Disease Control)
- WHO (World Health Organization)
- JAMA (Journal of the American Medical Association)
- BMJ (British Medical Journal)

## Prerequisites

- Python 3.11+
- PostgreSQL (for production) or SQLite (for development)
- Docker (optional, for containerization)

## Installation

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/Prshant-kumar1/Medical-News-Aggregator-backend.git
cd Medical-News-Aggregator-backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Update `.env` with your configuration:
```
DATABASE_URL=postgresql://medical_news_user:medical_news_password@localhost:5432/medical_news_db
FRONTEND_URL=http://localhost:3000
```

### Using Docker Compose (Recommended for Development)

1. Start PostgreSQL database:
```bash
docker-compose up -d
```

2. Run the application:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Running the Application

### Development Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Server
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Articles
- `GET /api/articles` - Get articles with pagination, filtering, and search
- `GET /api/articles/latest` - Get latest articles
- `GET /api/articles/trending` - Get trending articles (last 24 hours)
- `GET /api/articles/today` - Get today's articles
- `GET /api/articles/week` - Get articles from the past week

### Categories
- `GET /api/categories` - Get all categories
- `GET /api/categories/{category_name}/articles` - Get articles by category

### Sources
- `GET /api/articles/sources` - Get all news sources

### Health
- `GET /` - API status
- `GET /health` - Health check endpoint

## Environment Variables

- `DATABASE_URL`: PostgreSQL connection string (required for production)
- `FRONTEND_URL`: Frontend URL for CORS configuration (comma-separated for multiple URLs)

## Deployment

### Render (Recommended)

1. Create a PostgreSQL database on Render
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Set environment variables:
   - `DATABASE_URL`: (from Render PostgreSQL dashboard)
   - `FRONTEND_URL`: Your deployed frontend URL (e.g., `https://your-frontend.vercel.app`)
5. Deploy

The `render.yaml` file is included for Render configuration.

### Docker

Build and run with Docker:
```bash
docker build -t medical-news-backend .
docker run -p 8000:8000 --env-file .env medical-news-backend
```

## Database Setup

### Automatic
The application automatically creates tables on startup using SQLAlchemy.

### Manual (if needed)
```bash
python -c "from app.database import engine, Base; Base.metadata.create_all(bind=engine)"
```

## Adding Sample Data

Run the sample data script:
```bash
python add_sample_data.py
```

## Project Structure

```
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── routes/              # API route handlers
│   │   ├── articles.py
│   │   ├── categories.py
│   │   └── sources.py
│   ├── services/            # Business logic
│   │   ├── scheduler.py     # Article fetching scheduler
│   │   ├── categorizer.py   # Article categorization
│   │   └── deduplicator.py  # Duplicate detection
│   └── scrapers/            # News source scrapers
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose for PostgreSQL
└── render.yaml             # Render deployment configuration
```

## Scheduler

The application uses APScheduler to automatically fetch and store articles every 3 minutes. The scheduler starts automatically when the application launches.

## License

MIT
