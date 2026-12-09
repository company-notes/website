"""Browser page actions for discovering and opening the RSS subscription."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class SubscriptionPage:
    HEADER = (By.ID, 'cn-rss-link')
    DISCOVERY = (By.CSS_SELECTOR, 'link[rel="alternate"][type="application/rss+xml"]')
    FOOTER = (By.CSS_SELECTOR, '.md-footer a[href$="/feed.xml"]')
    ARTICLE_TITLE = (By.CSS_SELECTOR, 'main h1')

    def __init__(self, browser, wait, baseURL):
        self.browser = browser
        self.wait = wait
        self.baseURL = baseURL

    @property
    def headerLink(self):
        return self.wait.until(EC.element_to_be_clickable(self.HEADER))

    @property
    def footerLink(self):
        return self.wait.until(EC.presence_of_element_located(self.FOOTER))

    @property
    def discoveryURL(self):
        return self.browser.find_element(*self.DISCOVERY).get_attribute('href')

    def open(self, path):
        self.browser.get(self.baseURL + path)

    def subscribe(self, link):
        target = link.get_attribute('href')
        opensNewTab = link.get_attribute('target') == '_blank'
        handles = self.browser.window_handles
        link.click()

        if opensNewTab:
            self.wait.until(EC.new_window_is_opened(handles))
            newHandle = next(handle for handle in self.browser.window_handles if handle not in handles)
            self.browser.switch_to.window(newHandle)

        self.wait.until(EC.url_to_be(target))

    def openArticle(self, path):
        self.open(path)
        self.wait.until(EC.visibility_of_element_located(self.ARTICLE_TITLE))
