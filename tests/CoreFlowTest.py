"""A reader discovers a localized feed, subscribes, and opens an article."""

from html import unescape
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen
import xml.etree.ElementTree as ET

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.BrowserTestBase import BrowserTestBase
from tests.RSSFeedTest import ROOT
from SiteConfig import SiteConfig
from check_content import meta


class CoreFlowTest(BrowserTestBase):
    def _openSubscription(self, locale):
        self.browser.get(self.baseURL + locale.path)
        link = self.wait.until(EC.element_to_be_clickable((By.ID, 'cn-rss-link')))
        self.assertEqual(link.get_attribute('aria-label'), locale.rssLabel,
                         'Subscription link must have the localized accessible name')

        discovery = self.browser.find_element(
            By.CSS_SELECTOR, 'link[rel="alternate"][type="application/rss+xml"]')
        expected = self.baseURL + locale.path + 'feed.xml'
        self.assertEqual(discovery.get_attribute('href'), expected, 'Reader discovery targets wrong feed')
        self.assertEqual(link.get_attribute('href'), expected, 'Header and discovery must agree')

        footer = self.browser.find_element(By.CSS_SELECTOR, f'.md-footer a[href$="{locale.path}feed.xml"]')
        self.assertEqual(footer.get_attribute('href'), expected, 'Footer and header must agree')
        link.click()
        self.wait.until(EC.url_to_be(expected))
        with urlopen(self.browser.current_url, timeout=10) as response:
            self.assertEqual(response.status, 200, 'Feed must be reachable over HTTP')
            return ET.fromstring(response.read()).find('channel')

    def _verifyArticles(self, locale, channel, config):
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

        latestURL = urlparse(items[0].findtext('link')).path
        self.browser.get(self.baseURL + latestURL)
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'main h1')))
        self.assertEqual(urlparse(self.browser.current_url).path, latestURL, 'Article link must resolve')
        self.assertEqual(self.browser.find_element(By.ID, 'cn-rss-link').get_attribute('href'),
                         self.baseURL + locale.path + 'feed.xml', 'Article feed must retain its language')

    def testSubscribeAndReadInEachLanguage(self):
        """All localized homepages expose their own feed and lead to real published pages."""
        config = SiteConfig(ROOT)
        for locale in config.locales.values():
            with self.subTest(locale=locale.key):
                channel = self._openSubscription(locale)
                self._verifyArticles(locale, channel, config)
