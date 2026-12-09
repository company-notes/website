"""A reader discovers a localized feed, subscribes, and opens an article."""

from html import unescape
from urllib.parse import urlparse
from urllib.request import urlopen
import xml.etree.ElementTree as ET

from tests import ROOT
from tests.BrowserTestBase import BrowserTestBase
from tests.Pages import SubscriptionPage
from SiteConfig import SiteConfig
from check_content import meta


class CoreFlowTest(BrowserTestBase):
    def _openSubscription(self, page, locale, useFooter):
        page.open(locale.path)
        link = page.headerLink
        self.assertEqual(link.get_attribute('aria-label'), locale.rssLabel,
                         'Subscription link must have the localized accessible name')

        expected = self.baseURL + locale.path + 'feed.xml'
        self.assertEqual(page.discoveryURL, expected, 'Reader discovery targets wrong feed')
        self.assertEqual(link.get_attribute('href'), expected, 'Header and discovery must agree')
        self.assertEqual(page.footerLink.get_attribute('href'), expected, 'Footer and header must agree')

        page.subscribe(page.footerLink if useFooter else link)
        with urlopen(self.browser.current_url, timeout=10) as response:
            self.assertEqual(response.status, 200, 'Feed must be reachable over HTTP')
            return ET.fromstring(response.read()).find('channel')

    def _verifyArticles(self, page, locale, channel, config):
        source = ROOT / 'content' / locale.key / 'blog/posts'
        expected = {}
        for path in source.rglob('*.md'):
            data = meta(path)
            if data['status'] == 'published' and data.get('draft') is not True:
                expected[config.localizedURL(locale) + 'blog/' + data['slug'] + '/'] = data

        items = channel.findall('item')
        self.assertEqual(len(items), len(expected), 'Feed must contain exactly the published articles')
        self.assertEqual({item.findtext('guid') for item in items}, set(expected),
                         'Feed identities must match published article URLs')
        self.assertEqual(channel.findtext('language'), locale.language, 'Feed language differs')

        for item in items:
            url = item.findtext('link')
            self.assertEqual(item.findtext('title'), expected[url]['title'], 'Article title differs')
            self.assertEqual(unescape(item.findtext('description')), expected[url]['description'].strip(),
                             'Article summary differs')
            guid = item.find('guid')
            self.assertEqual(guid.text, url, 'Feed identity must be the article URL')
            self.assertEqual(guid.get('isPermaLink'), 'true', 'Feed identity must be a permalink')

            with urlopen(self.baseURL + urlparse(url).path, timeout=10) as response:
                self.assertEqual(response.status, 200, f'Article URL must resolve: {url}')

        latestURL = urlparse(items[0].findtext('link')).path
        page.openArticle(latestURL)
        self.assertEqual(urlparse(self.browser.current_url).path, latestURL, 'Article link must resolve')
        self.assertEqual(page.headerLink.get_attribute('href'), self.baseURL + locale.path + 'feed.xml',
                         'Article feed must retain its language')

    def testSubscribeAndReadInEachLanguage(self):
        """Readers can subscribe from the header or footer on desktop and mobile."""
        config = SiteConfig(ROOT)
        page = SubscriptionPage(self.browser, self.wait, self.baseURL)
        scenarios = ((1280, 900, False), (1280, 900, True), (390, 844, False))
        for locale, (width, height, useFooter) in zip(config.locales.values(), scenarios, strict=True):
            with self.subTest(locale=locale.key, width=width):
                self.browser.set_window_size(width, height)
                channel = self._openSubscription(page, locale, useFooter)
                self._verifyArticles(page, locale, channel, config)
