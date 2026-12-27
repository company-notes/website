#!/usr/bin/env python3
"""Build the independently localized Company Notes blogs."""

import argparse
import copy
from pathlib import Path
import subprocess
import sys
from urllib.parse import urljoin, urlparse

import yaml

from check_content import ContentValidation
from render_home import HomeRenderer
from nuwa_cms import BuildDirectory, LanguagePreference, Renderer, RobotsFile, RSSFeed, SiteBuilder, Sitemap
from SiteConfig import SiteConfig
from SiteFeeds import SiteFeeds
from seo_postprocess import SEOPostprocessor


class CompanyNotesRenderer(Renderer):
    ANALYTICS_PATH = 'javascripts/analytics.js'

    def __init__(self, root):
        self.root = root
        self.config = SiteConfig(root)

    @property
    def sharedScripts(self):
        """Return what the page template needs to pick a language and count visits."""
        languages = LanguagePreference(self.config)

        return {
            'languagePreference': {'source': languages.source, 'settings': languages.settings},
            'visitCounterTag': self.config.analytics.tag(f'/{self.ANALYTICS_PATH}'),
        }

    def prepareAssets(self):
        source = self.root / 'shared'

        for locale in self.config.locales:
            for subdir in ('stylesheets', 'javascripts', 'assets'):
                BuildDirectory(self.root / 'content' / locale).copyAssets(
                    source / subdir, Path(subdir))

    def _validateNavigation(self):
        for locale in self.config.locales:
            for path in self.config.navPaths:
                if not (self.root / 'content' / locale / path).is_file():
                    raise ValueError(f'Missing {locale}/{path}')

        print('All locale trees passed basic checks.')

    def validateSources(self):
        ContentValidation(self.root).validate()
        self._validateNavigation()

    def _localeBuildConfig(self, locale, site):
        config = copy.deepcopy(self.config.base)
        config.update({
            'site_url': self.config.localizedURL(locale),
            'site_description': locale.description,
            'docs_dir': f'content/{locale.key}',
            'site_dir': str(site / locale.prefix),
            'edit_uri': f'edit/main/content/{locale.key}/',
            'nav': [{label: path} for label, path in zip(locale.nav, self.config.navPaths)]
        })
        config['theme']['language'] = locale.theme
        config['extra']['locale'] = locale.key
        config['extra'].update(self.sharedScripts)

        feedPath = locale.path + RSSFeed.FILENAME
        config['extra']['rss'] = {'path': feedPath, 'label': locale.rssLabel}
        config['extra'].setdefault('social', []).append({
            'icon': 'fontawesome/solid/rss', 'link': feedPath, 'name': locale.rssLabel
        })

        return config

    def _buildLocale(self, locale, site):
        config = self._localeBuildConfig(locale, site)
        configPath = self.root / f'.mkdocs.{locale.key}.generated.yml'
        configPath.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False),
                             encoding='utf-8')
        print(f'Building {locale.key} -> {config["site_dir"]}', flush=True)

        try:
            subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--config-file',
                            str(configPath), '--clean'], cwd=self.root, check=True)
        finally:
            configPath.unlink(missing_ok=True)

    def writeHostingFiles(self, output):
        site = output.directory
        domain = urlparse(self.config.siteURL).hostname
        (site / 'CNAME').write_text(domain + '\n', encoding='utf-8')
        (site / '.nojekyll').write_text('', encoding='utf-8')

        RobotsFile.writePublic(site, [urljoin(self.config.localizedURL(locale), Sitemap.FILENAME)
                                      for locale in self.config.locales.values()])

    def prepare(self):
        self._validateNavigation()

        HomeRenderer(self.root).render()

        self.prepareAssets()

    def render(self, output):
        for locale in self.config.locales.values():
            self._buildLocale(locale, output.directory)

        (output.directory / self.ANALYTICS_PATH).write_text(self.config.analytics.source, encoding='utf-8')

    def publishMetadata(self, output):
        SEOPostprocessor(self.root).finalize(output.directory)
        SiteFeeds(self.config, self.root).write(output.directory)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare-only', action='store_true', dest='prepareOnly',
                        help='Copy shared assets for mkdocs serve')
    parser.add_argument('--validate-only', action='store_true', dest='validateOnly',
                        help='Check all locale source trees without building')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    renderer = CompanyNotesRenderer(root)

    if args.validateOnly:
        renderer.validateSources()
    elif args.prepareOnly:
        renderer.prepare()
        print('Assets prepared. Run: python -m mkdocs serve')
    else:
        SiteBuilder(root / 'site', renderer).build()
        print('Done: three localized sites and RSS feeds.')
