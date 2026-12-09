"""Adapt Company Notes articles and localized configuration to RSS."""

from pathlib import Path
from urllib.parse import urljoin

from ArticleCatalog import ArticleCatalog
from RSS import FeedEntry, RSSFeed


class SiteFeeds:
    def __init__(self, config, root: Path):
        self.config = config
        self.catalog = ArticleCatalog(root)

    def _readEntries(self, locale):
        baseURL = self.config.localizedURL(locale)
        for article in self.catalog.readArticles(locale.key):
            if not article.isPublished:
                continue

            data = article.metadata
            yield FeedEntry(str(data['title']), urljoin(baseURL, article.route),
                            str(data['description']).strip(), article.publishedDate)

    def write(self, site: Path):
        for locale in self.config.locales.values():
            feed = RSSFeed(self.config.siteName, self.config.localizedURL(locale),
                           locale.description, locale.language)
            feed.write(site / locale.prefix, self._readEntries(locale))
