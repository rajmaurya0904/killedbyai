"""Tests for scraper base class and registry mechanism."""

from typing import Any

from killedbyai.scraper import BaseScraper


def test_scraper_registry() -> None:
    # Clear registry for test isolation if needed, or check existing
    BaseScraper.registry.clear()

    class DummyScraper(BaseScraper):
        name = "dummy"

        def scrape(self) -> list[Any]:
            return [{"name": "test service"}]

    assert "dummy" in BaseScraper.registry
    assert BaseScraper.registry["dummy"] is DummyScraper

    instance = DummyScraper()
    assert instance.scrape() == [{"name": "test service"}]


def test_scraper_without_name_not_registered() -> None:
    BaseScraper.registry.clear()

    class UnnamedScraper(BaseScraper):
        def scrape(self) -> list[Any]:
            return []

    assert "" not in BaseScraper.registry
    assert len(BaseScraper.registry) == 0
