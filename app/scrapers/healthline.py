from .base import BaseScraper
from typing import List, Dict

class HealthlineScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="Healthline",
            rss_url="https://www.medicinenet.com/rss/general/Heart.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
