"""Add metadata to the compiled Pages site without touching visible article content.

MkDocs Material's extra.alternate entries are needed for the visible language
selector, but are also copied into <head> pointing to the *homepages* on every
article. Rewrite just the head of each built HTML file instead of removing that
selector. Leave the page body byte-for-byte unchanged.
"""
from __future__ import annotations

from datetime import date
from html import unescape
from pathlib import Path
import json
import re
import subprocess
import sys

from nuwa_cms import PageSEO, Sitemap

from check_content import meta
from SiteConfig import SiteConfig
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {'Field Notes': 'field-notes', 'Playbooks': 'playbooks', 'Toolkit': 'toolkit'}
VIDEO_SLUG = 'openwhispr-groq-cloudflare-typeless'
VIDEO_NAMES = {'zh-hant': 'OpenWhispr 語音輸入：最後的成果',
               'en': 'OpenWhispr dictation: The final result',
               'zh-hans': 'OpenWhispr 语音输入：最终成果'}

# All changes are restricted to <head> and, for zh-Hans, the root html lang.
HEAD = re.compile(r'(<head\b[^>]*>)(.*?)(</head\s*>)', re.I | re.S)
LANG_LINK = re.compile(r'[ \t]*<link\b[^>]*\brel=["\']alternate["\'][^>]*\bhreflang=["\'][^"\']+["\'][^>]*>\s*', re.I)
META = re.compile(r'<meta\s+name=["\'](?P<name>[^"\']+)["\']\s+content=["\'](?P<content>[^"\']*)["\']', re.I)
TITLE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
CANONICAL = re.compile(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)', re.I)


class SEOPostprocessor:
    def __init__(self, root: Path):
        self.root = root
        self.config = SiteConfig(root)
        self.seo = PageSEO(self.config)
        self.siteRoot = self.config.siteURL.rstrip('/')
        self.locales = {key: (locale.prefix, locale.language, locale.ogLocale)
                        for key, locale in self.config.locales.items()}

    def localePath(self, locale: str, route: str) -> str:
        return self.config.locales[locale].path + route


    def pageSource(self, locale: str, route: str) -> Path | None:
        """Locate an original content file for a durable last-modified date."""
        sourceDir = self.root / 'content' / locale
        if route.startswith('blog/') and route.count('/') == 2 and route.endswith('/'):
            slug = route.split('/')[1]
            candidates = list((sourceDir / 'blog/posts').glob(f'*-{slug}.md'))
            return candidates[0] if len(candidates) == 1 else None
        staticRoutes = {'about/': 'about.md', 'playbooks/organization/': 'playbooks/organization.md',
                         'playbooks/daily-operations/': 'playbooks/daily-operations.md'}
        path = sourceDir / staticRoutes[route] if route in staticRoutes else None
        return path if path and path.is_file() else None


    def lastModified(self, path: Path) -> str | None:
        """Use the source's real Git commit date, never the build timestamp."""
        try:
            rel = path.relative_to(self.root)
            result = subprocess.run(['git', '-C', str(self.root), 'log', '-1', '--format=%cs', '--', str(rel)],
                                    capture_output=True, text=True, timeout=15, check=True)
            raw = result.stdout.strip()
            return date.fromisoformat(raw).isoformat() if raw else None
        except (ValueError, OSError, subprocess.SubprocessError):
            return None


    def postMetadata(self, locale: str, route: str) -> dict | None:
        source = self.pageSource(locale, route)
        if not source or '/blog/posts/' not in source.as_posix():
            return None
        data = meta(source)
        if data.get('slug') != route.split('/')[1]:
            raise ValueError(f'Slug mismatch: {source}')
        return data


    def htmlPages(self, site: Path) -> dict[tuple[str, str], Path]:
        pages = {}
        for locale, (prefix, _, _) in self.locales.items():
            directory = site / prefix
            for page in directory.rglob('index.html'):
                # The default locale lives at site/, so skip the nested locales.
                rel = page.relative_to(directory).as_posix()
                if not prefix and rel.startswith(('en/', 'zh-hans/')):
                    continue
                route = '' if rel == 'index.html' else rel.removesuffix('index.html')
                pages[locale, route] = page
        return pages


    def readHeadTag(self, pattern: re.Pattern, head: str, default: str = '') -> str:
        match = pattern.search(head)
        return unescape(match.group(1).strip()) if match else default


    def description(self, head: str) -> str:
        for m in META.finditer(head):
            if m.group('name').lower() == 'description':
                return unescape(m.group('content'))
        return ''


    def renderCards(self, site: Path) -> None:
        """Generate metadata-only, 1200x630 PNGs with an OS-available font."""
        target = site / 'assets/social'
        target.mkdir(parents=True, exist_ok=True)
        cards = {
            'company-notes': ('#BDEAD8', '#183A37', 'COMPANY NOTES'),
            'field-notes': ('#92D3C5', '#173E39', 'FIELD NOTES'),
            'playbooks': ('#EDDC96', '#323F4B', 'PLAYBOOKS'),
            'toolkit': ('#A2C4F3', '#193E70', 'TOOLKIT'),
        }
        fonts = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                 '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf']
        fontpath = next((f for f in fonts if Path(f).is_file()), None)
        large = ImageFont.truetype(fontpath, 90) if fontpath else ImageFont.load_default()
        mid = ImageFont.truetype(fontpath, 46) if fontpath else ImageFont.load_default()
        small = ImageFont.truetype(fontpath, 24) if fontpath else ImageFont.load_default()
        for key, (bg, ink, label) in cards.items():
            img = Image.new('RGB', (1200, 630), bg)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((62, 56, 1138, 574), radius=35, outline=ink, width=6)
            d.rounded_rectangle((95, 94, 189, 188), radius=25, fill=ink)
            for y, width in [(121, 62), (143, 45), (165, 62)]:
                d.rounded_rectangle((110, y, 110 + width, y + 6), radius=3, fill=bg)
            d.text((218, 104), 'COMPANY NOTES', font=mid, fill=ink)
            d.line((98, 230, 1099, 230), fill=ink, width=5)
            d.text((95, 295), label, font=large, fill=ink, stroke_width=0)
            d.text((101, 510), 'REAL NOTES ON WORKING WITH AI', font=small, fill=ink)
            img.save(target / f'{key}.png', format='PNG', optimize=True)


    def updateHead(self, html: str, *, locale: str, route: str, pages: dict[tuple[str, str], Path]) -> str:
        match = HEAD.search(html)
        if not match:
            raise ValueError(f'No HTML head for {locale}/{route}')
        oldHead = match.group(2)

        canonical = self.readHeadTag(CANONICAL, oldHead)
        expectedUrl = self.siteRoot + self.localePath(locale, route)
        if canonical != expectedUrl:
            raise ValueError(f'Unexpected canonical {canonical} != {expectedUrl}')
        title = self.readHeadTag(TITLE, oldHead)
        desc = self.description(oldHead)
        if not title or not desc:
            raise ValueError(f'Missing original title/description: {locale}/{route}')
        info = self.postMetadata(locale, route)
        isReview = bool(info and info.get('status') == 'review')
        category = (info.get('categories') or [''])[0] if info else ''
        cover = CATEGORIES.get(category, 'company-notes')
        availableLocales = {key for key in self.locales if (key, route) in pages}
        alternatives = [] if isReview else self.seo.alternateLinks(route, availableLocales, self.config.defaultLocale)

        image = self.siteRoot + '/assets/social/' + cover + '.png'
        langValue = self.locales[locale][1]
        ogTitle = info.get('title') if info else title.removesuffix(' - Company Notes')
        tags = self.seo.socialTags(title=ogTitle, description=desc, canonical=canonical,
                                  image=image, ogLocale=self.locales[locale][2],
                                  imageWidth=1200, imageHeight=630, imageType='image/png')

        if info and not isReview:
            data = {
                '@type': 'BlogPosting', 'headline': info['title'], 'description': desc,
                'mainEntityOfPage': {'@type': 'WebPage', '@id': canonical},
                'url': canonical, 'inLanguage': langValue,
                'datePublished': str(info['date']), 'author': {'@type': 'Organization', 'name': 'Company Notes'},
                'publisher': {'@type': 'Organization', 'name': 'Company Notes', 'url': self.siteRoot + '/'},
                'image': [image],
            }
            source = self.pageSource(locale, route)
            modified = self.lastModified(source) if source else None
            if modified:
                data['dateModified'] = modified
            graph = [data]
            if route == 'blog/' + VIDEO_SLUG + '/':
                v = {
                    '@type': 'VideoObject', 'name': VIDEO_NAMES[locale],
                    'description': desc, 'inLanguage': langValue,
                    'thumbnailUrl': self.siteRoot + self.localePath(locale, 'assets/posts/openwhispr-typeless/My_Typeless_poster.jpg'),
                    'contentUrl': self.siteRoot + self.localePath(locale, 'assets/posts/openwhispr-typeless/My_Typeless.mp4'),
                    'uploadDate': str(info['date']), 'duration': 'PT10S',
                    'width': 832, 'height': 710,
                    'isPartOf': {'@id': canonical},
                }
                graph.append(v)
            structured = {'@context': 'https://schema.org', '@graph': graph}
            encoded = json.dumps(structured, ensure_ascii=False).replace('<', '\\u003c')
            tags.append('<script type="application/ld+json">' + encoded + '</script>')
        # The original Material auto-tags point to homepages, even on articles.
        # Strip all hreflang head links and emit exactly one per actual translation.
        cleanHead = LANG_LINK.sub('', oldHead)
        addition = '\n    ' + '\n    '.join(alternatives + tags) + '\n  '
        newHead = cleanHead + addition
        output = html[:match.start(2)] + newHead + html[match.end(2):]
        if locale == 'zh-hans':
            output, changed = re.subn(r'(<html\s+lang=["\'])zh(["\'])', r'\1zh-Hans\2', output, count=1)
            if changed != 1:
                raise ValueError('Expected zh-Hans html language normalization')
        # The only edits should be in <head> and the root html lang attribute.
        beforeBody = html.split('<body', 1)[1]
        afterBody = output.split('<body', 1)[1]
        if beforeBody != afterBody:
            raise ValueError('Postprocessor altered the visible body')
        return output


    def updateSitemaps(self, site: Path, pages: dict[tuple[str, str], Path]) -> None:
        for locale, (prefix, _, _) in self.locales.items():
            knownPages = {}
            excludedURLs = set()

            for (key, route), page in pages.items():
                if key != locale:
                    continue

                url = self.seo.pageURL(self.config.locales[key], route)
                head = HEAD.search(page.read_text(encoding='utf-8')).group(2)
                if re.search(r'<meta\s+name="robots"\s+content="[^"]*noindex', head, re.I):
                    excludedURLs.add(url)
                    knownPages[url] = None
                    continue

                source = self.pageSource(key, route)
                knownPages[url] = self.lastModified(source) if source else None

            Sitemap.reconcile(site / prefix / 'sitemap.xml', knownPages, excludedURLs)


    def finalize(self, site: Path) -> None:
        pages = self.htmlPages(site)
        if len(pages) < 20:
            raise ValueError('Site unexpectedly contains too few HTML pages')
        self.renderCards(site)

        for (locale, route), path in pages.items():
            old = path.read_text(encoding='utf-8')
            path.write_text(self.updateHead(old, locale=locale, route=route, pages=pages), encoding='utf-8')

        self.updateSitemaps(site, pages)

        print(f'SEO metadata verified and updated on {len(pages)} content pages across 3 locales.')


if __name__ == '__main__':
    SEOPostprocessor(ROOT).finalize(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'site')
