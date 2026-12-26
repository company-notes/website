"""Validate multilingual blog metadata and translated article identities."""

from pathlib import Path
import sys

from nuwa_cms import ArticleTranslations, MarkdownDocument
from EditorialCatalog import EditorialCatalog
from SiteConfig import SiteConfig

ROOT = Path(__file__).resolve().parents[1]

meta = MarkdownDocument.readMetadata


class ContentValidation:
    SHARED_FIELDS = ('featured_image',)

    def __init__(self, root: Path):
        self.root = root
        self.config = SiteConfig(root)

    def validate(self):
        catalogs = {locale: EditorialCatalog(self.root, locale) for locale in self.config.locales}
        count = ArticleTranslations(catalogs, self.config.defaultLocale, siteFields=self.SHARED_FIELDS).validate()

        print(f'Validated {count} posts across {len(catalogs)} languages.')


if __name__ == '__main__':
    try:
        ContentValidation(ROOT).validate()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
