"""Expose validated article metadata and editorial visibility to site builders."""

from dataclasses import dataclass
from datetime import date, datetime
from enum import IntEnum
from pathlib import Path

from check_content import check_post


class PublicationStatus(IntEnum):
    REVIEW = 1
    PUBLISHED = 2


@dataclass(frozen=True)
class Article:
    metadata: dict

    @property
    def status(self):
        return PublicationStatus[self.metadata['status'].upper()]

    @property
    def isVisible(self):
        return self.metadata.get('draft') is not True

    @property
    def isPublished(self):
        return self.isVisible and self.status == PublicationStatus.PUBLISHED

    @property
    def route(self):
        return f"blog/{self.metadata['slug']}/"

    @property
    def publishedDate(self):
        value = self.metadata['date']
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value

        return date.fromisoformat(value)


class ArticleCatalog:
    def __init__(self, root: Path):
        self.root = root

    def readArticles(self, locale):
        directory = self.root / 'content' / locale / 'blog/posts'
        for path in sorted(directory.rglob('*.md')):
            yield Article(check_post(path, locale, root=self.root))
