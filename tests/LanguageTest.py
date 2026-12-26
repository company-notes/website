"""Readers arrive in a language they can read, in a real browser."""

from urllib.parse import urlsplit

from selenium.webdriver.support import expected_conditions as EC

from tests.BrowserTestBase import BrowserTestBase


class LanguageTest(BrowserTestBase):
    browserLanguages = 'ja,zh-CN'

    def testSharedArticleOpensInTheReadersSecondLanguage(self):
        """A Japanese reader who also knows Chinese opens a shared article and receives the Chinese one they can read."""
        self.browser.get(self.baseURL + '/blog/grok-bot-backup/?utm_source=share#export')
        self.wait.until(EC.url_contains('/zh-hans/'))

        address = urlsplit(self.browser.current_url)
        self.assertEqual(address.path, '/zh-hans/blog/grok-bot-backup/', 'The same article should open')
        self.assertEqual((address.query, address.fragment), ('utm_source=share', 'export'),
                         'The campaign and the position in the article should survive')
