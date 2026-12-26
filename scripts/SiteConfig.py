"""Resolve locale configuration from the existing MkDocs language links."""

from dataclasses import dataclass
import json
from pathlib import Path
from urllib.parse import urlsplit

import yaml

from nuwa_cms import Analytics, LocaleConfig as CMSLocaleConfig, SiteConfig as CMSSiteConfig


@dataclass(frozen=True)
class LocaleConfig(CMSLocaleConfig):
    theme: str
    nav: tuple
    rssLabel: str


class SiteConfig(CMSSiteConfig):
    def __init__(self, root: Path):
        self.base = yaml.safe_load((root / 'mkdocs.yml').read_text(encoding='utf-8'))
        localeData = json.loads((root / 'templates/locales.json').read_text(encoding='utf-8'))
        locales = []

        navigation = self.base['nav']
        if any(len(item) != 1 for item in navigation):
            raise ValueError('Each top-level navigation item must have one label and route')
        self.navPaths = tuple(next(iter(item.values())) for item in navigation)

        defaultLocale = self.base['extra']['locale']
        localeData[defaultLocale].update({
            'nav': [next(iter(item)) for item in navigation],
            'theme': self.base['theme']['language'],
            'description': self.base['site_description']
        })

        for alternate in self.base['extra']['alternate']:
            key = alternate['lang'].lower()
            data = localeData[key]
            if len(data['nav']) != len(self.navPaths):
                raise ValueError(f'Invalid navigation configuration: {key}')

            locales.append(LocaleConfig(
                key=key, prefix=alternate['link'].strip('/'), language=alternate['lang'],
                theme=data['theme'], description=data['description'], nav=tuple(data['nav']),
                ogLocale=data['og_locale'], rssLabel=data['rss_label']
            ))

        super().__init__(self.base['site_name'], self.base['site_url'], locales, defaultLocale=defaultLocale)

        visitCounter = self.base['extra']['visit_counter']
        self.analytics = Analytics(visitCounter['endpoint'], visitCounter['website_id'], urlsplit(self.siteURL).hostname)

        if set(self.locales) != set(localeData):
            raise ValueError('Locale settings must match MkDocs language links')
