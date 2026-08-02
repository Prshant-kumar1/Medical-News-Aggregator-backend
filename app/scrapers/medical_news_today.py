from .base import BaseScraper
from typing import List, Dict

class MedicalNewsTodayScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="Medical News Today",
            rss_url="https://www.medicinenet.com/rss/general/General.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
