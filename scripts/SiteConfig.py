"""Resolve locale configuration from the existing MkDocs language links."""

from dataclasses import dataclass
import json
from pathlib import Path
from urllib.parse import urljoin

import yaml


@dataclass(frozen=True)
class LocaleConfig:
    key: str
    prefix: str
    language: str
    theme: str
    description: str
    nav: tuple
    ogLocale: str
    rssLabel: str

    @property
    def path(self):
        return f'/{self.prefix}/' if self.prefix else '/'


class SiteConfig:
    NAV_PATHS = ('index.md', 'blog/index.md', 'playbooks/index.md',
                 'toolkit/index.md', 'about.md')

    def __init__(self, root: Path):
        self.base = yaml.safe_load((root / 'mkdocs.yml').read_text(encoding='utf-8'))
        localeData = json.loads((root / 'templates/locales.json').read_text(encoding='utf-8'))
        self.siteName = self.base['site_name']
        self.siteURL = self.base['site_url']
        self.locales = {}

        for alternate in self.base['extra']['alternate']:
            key = alternate['lang'].lower()
            data = localeData[key]
            if len(data['nav']) != len(self.NAV_PATHS):
                raise ValueError(f'Invalid navigation configuration: {key}')

            self.locales[key] = LocaleConfig(
                key=key, prefix=alternate['link'].strip('/'), language=alternate['lang'],
                theme=data['theme'], description=data['description'], nav=tuple(data['nav']),
                ogLocale=data['og_locale'], rssLabel=data['rss_label']
            )

        if set(self.locales) != set(localeData):
            raise ValueError('Locale settings must match MkDocs language links')

    def localizedURL(self, locale):
        return urljoin(self.siteURL, locale.path)
