from .base import BaseScraper
from typing import List, Dict

class CDCScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="CDC",
            rss_url="https://www.medicinenet.com/rss/general/Infectious_Disease.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
