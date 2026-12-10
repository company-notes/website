"""Ensure SEO enrichment cannot reflow or replace page content."""
import unittest
from pathlib import Path

from tests import ROOT
from seo_postprocess import HEAD, SEOPostprocessor


class SEOHeadOnlyTest(unittest.TestCase):
    def testHeadMetadataKeepsVisibleBodyUnchangedAndLanguageTargetsCorrect(self):
        canonical = "https://company-notes.com/zh-hans/"
        raw = (
            '<!doctype html>\n<html lang="zh" class="no-js"><head>'
            '<meta name="description" content="Short intro.">'
            '<link rel="canonical" href="' + canonical + '">'
            '<link rel="alternate" href="/" hreflang="zh-Hant">'
            '<link rel="alternate" href="/en/" hreflang="en">'
            '<link rel="alternate" href="/zh-hans/" hreflang="zh-Hans">'
            '<title>Company Notes - Company Notes</title></head>'
            '<body><main><h1>Text unchanged</h1><p>Visible content.</p></main></body></html>'
        )
        pages = {(locale, ''): Path(locale) for locale in ('zh-hant', 'en', 'zh-hans')}
        output = SEOPostprocessor(ROOT).updateHead(raw, locale='zh-hans', route='', pages=pages)

        self.assertEqual(output.split('<body', 1)[1], raw.split('<body', 1)[1],
            "SEO processing must preserve the visible body byte for byte")
        self.assertIn('<html lang="zh-Hans"', output,
            "The Simplified Chinese page must use the correct HTML language")
        head = HEAD.search(output).group(2)

        self.assertEqual(head.count('rel="alternate"'), 4,
            "Exactly four alternate links must be emitted")
        self.assertIn('href="https://company-notes.com/en/"', head,
            "English alternate must target the English route")
        self.assertIn('href="https://company-notes.com/"', head,
            "Traditional Chinese alternate must target the root route")
        self.assertIn('href="https://company-notes.com/zh-hans/"', head,
            "Simplified Chinese alternate must target the Simplified Chinese route")
        self.assertNotIn('rel="alternate" href="/en/"', head,
            "Old relative alternate links must be removed")
        self.assertIn('property="og:image"', head,
            "Social image metadata must be present")
        self.assertIn('name="twitter:card"', head,
            "Twitter card metadata must be present")


if __name__ == "__main__":
    unittest.main()
