"""Validate multilingual blog metadata and translated article identities."""

from pathlib import Path
import sys

from nuwa_cms import MarkdownDocument
from EditorialCatalog import EditorialCatalog
from SiteConfig import SiteConfig

ROOT = Path(__file__).resolve().parents[1]
LANGS = tuple(SiteConfig(ROOT).locales)

meta = MarkdownDocument.readMetadata


class ContentValidation:
    SOURCE_LOCALE = 'zh-hant'
    SHARED_FIELDS = ('slug', 'date', 'categories', 'featured', 'featured_order',
                     'featured_image', 'status', 'draft')

    def __init__(self, root: Path):
        self.root = root
        self.locales = tuple(SiteConfig(root).locales)

    def _localeArticles(self, locale):
        catalog = EditorialCatalog(self.root, locale)

        return {article.path.relative_to(catalog.directory).as_posix(): article
                for article in catalog.readArticles()}

    def _translationErrors(self, sourceArticles, translatedArticles, locale):
        for name, source in sourceArticles.items():
            translated = translatedArticles.get(name)
            if translated is None:
                yield f'{name}: missing {locale} translation'
                continue

            for key in self.SHARED_FIELDS:
                if source.metadata.get(key) != translated.metadata.get(key):
                    yield f'{locale}/{name}: {key} differs from {self.SOURCE_LOCALE}'

        for name in translatedArticles.keys() - sourceArticles.keys():
            yield f'{locale}/{name}: no source article'

    def validate(self):
        sourceArticles = self._localeArticles(self.SOURCE_LOCALE)
        errors = []

        for locale in self.locales:
            if locale == self.SOURCE_LOCALE:
                continue

            translatedArticles = self._localeArticles(locale)
            errors.extend(self._translationErrors(sourceArticles, translatedArticles, locale))

        if errors:
            raise ValueError('Content validation failed:\n' + '\n'.join(' - ' + error for error in errors))

        print(f'Validated {len(sourceArticles)} posts across {len(self.locales)} languages.')


def validate():
    ContentValidation(ROOT).validate()


if __name__ == '__main__':
    try:
        validate()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
