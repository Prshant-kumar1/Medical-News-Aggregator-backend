from .base import BaseScraper
from typing import List, Dict

class HarvardHealthScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="Harvard Health",
            rss_url="https://www.medicinenet.com/rss/general/Mental_Health.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
