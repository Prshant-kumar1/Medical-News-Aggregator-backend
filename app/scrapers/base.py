from abc import ABC, abstractmethod
from typing import List, Dict, Optional
import feedparser
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BaseScraper(ABC):
    def __init__(self, source_name: str, rss_url: str, source_url: str):
        self.source_name = source_name
        self.rss_url = rss_url
        self.source_url = source_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    @abstractmethod
    def fetch_articles(self) -> List[Dict]:
        pass

    def parse_rss(self) -> List[Dict]:
        articles = []
        try:
            feed = feedparser.parse(self.rss_url)
            logger.info(f"Fetched {len(feed.entries)} entries from {self.source_name}")
            
            for entry in feed.entries:
                article = self.parse_rss_entry(entry)
                if article:
                    articles.append(article)
        except Exception as e:
            logger.error(f"Error parsing RSS for {self.source_name}: {e}")
        
        return articles

    def parse_rss_entry(self, entry) -> Optional[Dict]:
        try:
            title = entry.get('title', '')
            article_url = entry.get('link', '')
            
            if not title or not article_url:
                return None
            
            summary = self.extract_summary(entry)
            image_url = self.extract_image(entry)
            published_at = self.extract_date(entry)
            author = self.extract_author(entry)
            
            return {
                'title': title,
                'summary': summary,
                'image_url': image_url,
                'source': self.source_name,
                'source_url': self.source_url,
                'article_url': article_url,
                'author': author,
                'published_at': published_at,
                'tags': '[]'
            }
        except Exception as e:
            logger.error(f"Error parsing entry from {self.source_name}: {e}")
            return None

    def extract_summary(self, entry) -> str:
        summary = entry.get('summary', '')
        if summary:
            soup = BeautifulSoup(summary, 'html.parser')
            return soup.get_text()[:500]
        return ''

    def extract_image(self, entry) -> Optional[str]:
        # Try to get image from enclosure
        if 'enclosures' in entry and entry.enclosures:
            for enclosure in entry.enclosures:
                if enclosure.get('type', '').startswith('image/'):
                    return enclosure.get('href')
        
        # Try to get image from media_content
        if 'media_content' in entry and entry.media_content:
            for media in entry.media_content:
                if media.get('type', '').startswith('image/'):
                    return media.get('url')
        
        # Try to extract from summary HTML
        summary = entry.get('summary', '')
        if summary:
            soup = BeautifulSoup(summary, 'html.parser')
            img = soup.find('img')
            if img and img.get('src'):
                return img['src']
        
        return None

    def extract_date(self, entry) -> Optional[datetime]:
        if 'published' in entry:
            try:
                return datetime.strptime(entry.published, '%a, %d %b %Y %H:%M:%S %z')
            except:
                try:
                    return datetime.strptime(entry.published, '%a, %d %b %Y %H:%M:%S %Z')
                except:
                    pass
        return None

    def extract_author(self, entry) -> Optional[str]:
        if 'author' in entry:
            return entry.author
        return None

    def scrape_html(self, url: str) -> Optional[BeautifulSoup]:
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            logger.error(f"Error scraping HTML from {url}: {e}")
            return None
