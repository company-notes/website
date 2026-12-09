#!/usr/bin/env python3
"""Build the independently localized Company Notes blogs."""

import argparse
import copy
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlparse

import yaml

from check_content import validate
from render_home import render_homepages
from RSS import RSSFeed
from SiteConfig import SiteConfig
from SiteFeeds import SiteFeeds
from seo_postprocess import finalize


class SiteBuilder:
    def __init__(self, root):
        self.root = root
        self.config = SiteConfig(root)
        self.site = root / 'site'

    def prepareAssets(self):
        source = self.root / 'shared'
        for locale in self.config.locales:
            for subdir in ('stylesheets', 'javascripts', 'assets'):
                directory = source / subdir
                destination = self.root / 'content' / locale / subdir
                destination.mkdir(parents=True, exist_ok=True)

                for path in directory.rglob('*'):
                    if path.is_file():
                        target = destination / path.relative_to(directory)
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(path, target)

    def validateSources(self):
        validate()
        for locale in self.config.locales:
            for path in self.config.navPaths:
                if not (self.root / 'content' / locale / path).is_file():
                    raise ValueError(f'Missing {locale}/{path}')

        print('All locale trees passed basic checks.')

    def _localeBuildConfig(self, locale):
        config = copy.deepcopy(self.config.base)
        config.update({
            'site_url': self.config.localizedURL(locale),
            'site_description': locale.description,
            'docs_dir': f'content/{locale.key}',
            'site_dir': str(self.site / locale.prefix),
            'edit_uri': f'edit/main/content/{locale.key}/',
            'nav': [{label: path} for label, path in zip(locale.nav, self.config.navPaths)]
        })
        config['theme']['language'] = locale.theme
        config['extra']['locale'] = locale.key

        feedPath = locale.path + RSSFeed.FILENAME
        config['extra']['rss'] = {'path': feedPath, 'label': locale.rssLabel}
        config['extra'].setdefault('social', []).append({
            'icon': 'fontawesome/solid/rss', 'link': feedPath, 'name': locale.rssLabel
        })
        return config

    def _buildLocale(self, locale):
        config = self._localeBuildConfig(locale)
        configPath = self.root / f'.mkdocs.{locale.key}.generated.yml'
        configPath.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False),
                             encoding='utf-8')
        print(f'Building {locale.key} -> {config["site_dir"]}', flush=True)

        try:
            subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--config-file',
                            str(configPath), '--clean'], cwd=self.root, check=True)
        finally:
            configPath.unlink(missing_ok=True)

    def _writeHostingFiles(self):
        domain = urlparse(self.config.siteURL).hostname
        (self.site / 'CNAME').write_text(domain + '\n', encoding='utf-8')
        (self.site / '.nojekyll').write_text('', encoding='utf-8')

        sitemaps = ''.join(f'Sitemap: {self.config.localizedURL(locale)}sitemap.xml\n'
                           for locale in self.config.locales.values())
        (self.site / 'robots.txt').write_text('User-agent: *\nAllow: /\n' + sitemaps,
                                             encoding='utf-8')

    def build(self):
        self.validateSources()
        render_homepages()
        self.prepareAssets()

        if self.site.exists():
            shutil.rmtree(self.site)
        self.site.mkdir()

        for locale in self.config.locales.values():
            self._buildLocale(locale)

        finalize(self.site)
        SiteFeeds(self.config, self.root).write(self.site)
        self._writeHostingFiles()

        print('Done: three localized sites and RSS feeds.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare-only', action='store_true', dest='prepareOnly',
                        help='Copy shared assets for mkdocs serve')
    parser.add_argument('--validate-only', action='store_true', dest='validateOnly',
                        help='Check all locale source trees without building')
    args = parser.parse_args()
    builder = SiteBuilder(Path(__file__).resolve().parents[1])

    if args.validateOnly:
        builder.validateSources()
    elif args.prepareOnly:
        render_homepages()
        builder.prepareAssets()
        print('Assets prepared. Run: python -m mkdocs serve')
    else:
        builder.build()
