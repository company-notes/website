"""Validate multilingual blog metadata, categories, covers and translated slugs."""

from pathlib import Path
import sys

from nuwa_cms import Article, MarkdownDocument
from EditorialCatalog import EditorialCatalog

from SiteConfig import SiteConfig

ROOT = Path(__file__).resolve().parents[1]
LANGS = tuple(SiteConfig(ROOT).locales)


# The public metadata reader is also used by the SEO audit and editorial tests.
meta = MarkdownDocument.readMetadata


def check_post(path, locale, *, root=None):
    catalog = EditorialCatalog(ROOT if root is None else root, locale)
    article = Article.read(path)
    catalog.validateArticle(article)

    return article.metadata


def validate():
    index = {l: {p.relative_to(ROOT / 'content' / l / 'blog' / 'posts').as_posix(): p
                 for p in (ROOT / 'content' / l / 'blog' / 'posts').rglob('*.md')} for l in LANGS}
    errors = []
    metadata = {}
    slugs = {}

    for l, entries in index.items():
        slugs[l] = set()
        for name, p in entries.items():
            try:
                d = check_post(p, l)
                if d['slug'] in slugs[l]:
                    raise ValueError(f'{p}: duplicate slug')
                slugs[l].add(d['slug'])
                metadata[(l, name)] = d
            except ValueError as e:
                errors.append(str(e))

    for name in index['zh-hant']:
        source = metadata.get(('zh-hant', name))
        for l in ('en', 'zh-hans'):
            translated = metadata.get((l, name))
            if translated is None:
                errors.append(f'{name}: missing {l} translation')
                continue
            if source:
                for key in ('slug', 'date', 'categories', 'featured', 'featured_order', 'featured_image', 'status', 'draft'):
                    if source.get(key) != translated.get(key):
                        errors.append(f'{l}/{name}: {key} differs from zh-hant')

    for l in ('en', 'zh-hans'):
        for name in index[l]:
            if name not in index['zh-hant']:
                errors.append(f'{l}/{name}: no source article')

    if errors:
        raise ValueError('Content validation failed:\n' + '\n'.join(' - ' + x for x in errors))
    print(f'Validated {len(index["zh-hant"])} posts across three languages.')


if __name__ == '__main__':
    try:
        validate()
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
