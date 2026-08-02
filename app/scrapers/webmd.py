from .base import BaseScraper
from typing import List, Dict

class WebMDScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="WebMD",
            rss_url="https://www.medicinenet.com/rss/daily_health_news.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
