"""Base scraper class and registry mechanism for scraping sunset data sources."""

from abc import ABC, abstractmethod
from typing import Any


class BaseScraper(ABC):
    """Abstract base class for all sunset data scrapers."""

    name: str = ""
    registry: dict[str, type["BaseScraper"]] = {}

    def __init_subclass__(subclass, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if subclass.name:
            BaseScraper.registry[subclass.name] = subclass

    @abstractmethod
    def scrape(self) -> list[dict[str, Any]]:
        """Scrape data source and return list of raw service records."""
        pass
