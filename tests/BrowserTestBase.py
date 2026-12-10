"""Company Notes browser test configuration."""

from nuwa_cms.testing import BrowserTestBase as StaticSiteBrowserTestBase
from tests import ROOT


class BrowserTestBase(StaticSiteBrowserTestBase):
    siteDirectory = ROOT / 'site'
