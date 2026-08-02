from .base import BaseScraper
from typing import List, Dict

class NIHScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            source_name="NIH News",
            rss_url="https://www.medicinenet.com/rss/general/Cancer.xml",
            source_url="https://www.medicinenet.com"
        )

    def fetch_articles(self) -> List[Dict]:
        return self.parse_rss()
