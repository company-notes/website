"""RSS 2.0 serialization independent of the site generator or editorial policy."""

from dataclasses import dataclass
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
from urllib.parse import urljoin
import xml.etree.ElementTree as ET


@dataclass(frozen=True)
class FeedEntry:
    title: str
    url: str
    description: str
    publishedDate: date


class RSSFeed:
    FILENAME = 'feed.xml'
    ATOM_NAMESPACE = 'http://www.w3.org/2005/Atom'

    def __init__(self, title, siteURL, description, language):
        self.title = title
        self.siteURL = siteURL
        self.description = description
        self.language = language

    @property
    def feedURL(self):
        return urljoin(self.siteURL, self.FILENAME)

    @staticmethod
    def _formatDate(day):
        return format_datetime(datetime.combine(day, time.min, tzinfo=timezone.utc), usegmt=True)

    @staticmethod
    def _appendFields(parent, fields):
        for key, value in fields.items():
            ET.SubElement(parent, key).text = value

    def _appendEntry(self, channel, entry):
        item = ET.SubElement(channel, 'item')
        self._appendFields(item, {
            'title': entry.title,
            'link': entry.url,
            'description': escape(entry.description),
            'pubDate': self._formatDate(entry.publishedDate)
        })
        ET.SubElement(item, 'guid', {'isPermaLink': 'true'}).text = entry.url

    def write(self, directory: Path, entries):
        ordered = sorted(entries, key=lambda entry: (entry.publishedDate, entry.url), reverse=True)
        if len({entry.url for entry in ordered}) != len(ordered):
            raise ValueError('RSS entries must have unique permanent URLs')

        root = ET.Element('rss', {'version': '2.0', 'xmlns:atom': self.ATOM_NAMESPACE})
        channel = ET.SubElement(root, 'channel')
        self._appendFields(channel, {
            'title': self.title,
            'link': self.siteURL,
            'description': escape(self.description),
            'language': self.language
        })
        ET.SubElement(channel, 'atom:link', {
            'href': self.feedURL, 'rel': 'self', 'type': 'application/rss+xml'
        })

        for entry in ordered:
            self._appendEntry(channel, entry)

        directory.mkdir(parents=True, exist_ok=True)
        path = directory / self.FILENAME
        ET.indent(root, space='  ')
        ET.ElementTree(root).write(path, encoding='utf-8', xml_declaration=True)

        return path
