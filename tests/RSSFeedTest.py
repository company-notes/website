"""Exercise publication and revision against actual generated feeds."""

from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
import xml.etree.ElementTree as ET

import yaml

from tests import ROOT

from SiteConfig import SiteConfig
from SiteFeeds import SiteFeeds


class RSSFeedTest(TestCase):
    def setUp(self):
        self.workspace = TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.site = self.root / 'site'
        self.config = SiteConfig(ROOT)
        self.feeds = SiteFeeds(self.config, self.root)

        cover = self.root / 'shared/assets/covers/sample.svg'
        cover.parent.mkdir(parents=True)
        cover.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding='utf-8')

    def _writeArticle(self, slug, day, status, draft=False, title=None):
        for locale in self.config.locales:
            path = self.root / 'content' / locale / 'blog/posts' / f'{day}-{slug}.md'
            path.parent.mkdir(parents=True, exist_ok=True)
            metadata = {
                'title': f'{title or slug} & 企業 ({locale})',
                'date': day, 'slug': slug, 'description': 'A summary <with> & Unicode 文章',
                'categories': ['Toolkit'], 'tags': [], 'featured_image': 'assets/covers/sample.svg',
                'status': status, 'draft': draft
            }
            path.write_text('---\n' + yaml.safe_dump(metadata, allow_unicode=True) +
                            '---\n# Article\n\nFull text only.\n<!-- more -->\nMore text.',
                            encoding='utf-8')

    def _readChannel(self, locale):
        return ET.parse(self.site / locale.prefix / 'feed.xml').getroot().find('channel')

    def testPublishAndReviseArticle(self):
        """A reviewed article appears once in each feed and keeps its identity after editing."""
        self._writeArticle('first', '2026-01-01', 'published')
        self._writeArticle('second', '2026-01-02', 'review')
        self._writeArticle('private', '2026-01-03', 'published', draft=True)
        self.feeds.write(self.site)

        original = {}
        for locale in self.config.locales.values():
            channel = self._readChannel(locale)
            items = channel.findall('item')
            self.assertEqual(len(items), 1, 'Only a public published article belongs in RSS')
            original[locale.key] = items[0].findtext('guid')

        self._writeArticle('second', '2026-01-02', 'published')
        self.feeds.write(self.site)
        self._writeArticle('first', '2026-01-01', 'published', title='Updated title')
        self.feeds.write(self.site)

        for locale in self.config.locales.values():
            channel = self._readChannel(locale)
            baseURL = self.config.localizedURL(locale)
            items = channel.findall('item')
            self.assertEqual(channel.findtext('language'), locale.language, 'Feed language differs')
            self.assertEqual(channel.findtext('link'), baseURL, 'Wrong site URL')
            self.assertEqual(channel.find('{http://www.w3.org/2005/Atom}link').get('href'),
                             baseURL + 'feed.xml', 'Wrong feed self URL')

            self.assertEqual([item.findtext('link') for item in items],
                             [baseURL + 'blog/second/', baseURL + 'blog/first/'],
                             'Articles must appear newest first without draft entries')
            revised = items[1]
            self.assertEqual(revised.findtext('guid'), original[locale.key],
                             'Editing an article must preserve its permanent identity')
            self.assertEqual(revised.findtext('pubDate'), 'Thu, 01 Jan 2026 00:00:00 GMT',
                             'Editing must preserve the publication date')
            self.assertIn('Updated title & 企業', revised.findtext('title'), 'Title revision was lost')
            self.assertEqual(unescape(revised.findtext('description')), 'A summary <with> & Unicode 文章',
                             'Feed must contain the localized metadata summary, not article body')

        snapshots = {locale.key: (self.site / locale.prefix / 'feed.xml').read_bytes()
                     for locale in self.config.locales.values()}
        self.feeds.write(self.site)
        for locale in self.config.locales.values():
            self.assertEqual((self.site / locale.prefix / 'feed.xml').read_bytes(),
                             snapshots[locale.key], 'An unchanged rebuild must preserve the feed')
