"""Company Notes article policies and source locations."""

from datetime import date, datetime
from pathlib import Path

from nuwa_cms import ArticleCatalog, PublicationStatus


class EditorialCatalog(ArticleCatalog):
    CATEGORIES = {'Field Notes', 'Playbooks', 'Toolkit'}

    def __init__(self, root: Path, locale):
        self.root = root
        super().__init__(root / 'content' / locale / 'blog/posts', self.validateArticle)

    def validateArticle(self, article):
        path = article.path
        data = article.metadata

        for key in ('title', 'date', 'slug', 'description', 'categories', 'tags', 'featured_image', 'status'):
            if key not in data:
                raise ValueError(f'{path}: missing {key}')

        article.slug
        if not isinstance(data['date'], (date, datetime, str)):
            raise ValueError(f'{path}: invalid date')
        if data['status'] not in tuple(status.name.lower() for status in PublicationStatus):
            raise ValueError(f'{path}: status must be review or published')

        if not isinstance(data['categories'], list) or len(data['categories']) != 1 or data['categories'][0] not in self.CATEGORIES:
            raise ValueError(f'{path}: categories must be one of {sorted(self.CATEGORIES)}')
        if not isinstance(data['tags'], list):
            raise ValueError(f'{path}: tags must be a list')

        if not isinstance(data.get('featured', False), bool):
            raise ValueError(f'{path}: featured must be boolean')
        order = data.get('featured_order', 9999)
        if isinstance(order, bool) or not isinstance(order, int) or order < 1:
            raise ValueError(f'{path}: invalid featured_order')

        image = str(data['featured_image'])
        if not image.startswith('assets/covers/') or '..' in image or not image.endswith(('.png', '.jpg', '.jpeg', '.webp', '.svg')):
            raise ValueError(f'{path}: invalid featured_image path')
        if not (self.root / 'shared/assets/covers' / image.removeprefix('assets/covers/')).is_file():
            raise ValueError(f'{path}: featured_image does not exist: {image}')

