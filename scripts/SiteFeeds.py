"""Configure the shared CMS feeds with Company Notes editorial rules."""

from functools import partial

from nuwa_cms import SiteFeeds as CMSFeeds
from EditorialCatalog import EditorialCatalog


class SiteFeeds(CMSFeeds):
    def __init__(self, config, root):
        super().__init__(config, partial(EditorialCatalog, root))
