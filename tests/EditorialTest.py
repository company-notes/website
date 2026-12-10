"""Editorial publishing regression checks: category placement, featured order and drafts."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

from tests import ROOT as SOURCE
from check_content import ContentValidation, meta
from render_home import HomeRenderer, HomePostIndex


class EditorialTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace=tempfile.TemporaryDirectory(prefix='company-notes-tests-')
        cls.root=Path(cls.workspace.name)
        for item in ('content','shared','templates'):shutil.copytree(SOURCE/item,cls.root/item)
        shutil.copy2(SOURCE / 'mkdocs.yml', cls.root / 'mkdocs.yml')
        cls.addClassCleanup(cls.workspace.cleanup)
        cls.renderer = HomeRenderer(cls.root)

    def testPrepareLocalPreview(self):
        """An editor prepares generated content and assets without publishing a site."""
        with tempfile.TemporaryDirectory(prefix='company-notes-prepare-') as directory:
            root = Path(directory)
            for item in ('content', 'shared', 'templates', 'scripts'):
                shutil.copytree(SOURCE / item, root / item)
            shutil.copy2(SOURCE / 'mkdocs.yml', root / 'mkdocs.yml')

            result = subprocess.run([sys.executable, 'scripts/build_site.py', '--prepare-only'],
                                    cwd=root, capture_output=True, text=True, timeout=120)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse((root / 'site').exists(), 'Preparing local preview must not publish a site')
            self.assertTrue((root / 'content/en/stylesheets/site.css').is_file(),
                            'A local preview must contain the shared stylesheet')
            self.assertIn('id="guides"', (root / 'content/en/index.md').read_text(encoding='utf-8'),
                          'A local preview must generate the editorial homepage')

    def testHomepageUsesCurrentBlogMetadata(self):
        # Never fix the article count or featured slugs: new posts should not break CI.
        ContentValidation(self.root).validate()
        self.renderer.render()

        items = self.renderer.readPosts('zh-hant')
        sourcePosts = (self.root / 'content/zh-hant/blog/posts').rglob('*.md')
        expectedCount = sum(not meta(p).get('draft', False) for p in sourcePosts)
        self.assertEqual(len(items), expectedCount,
            "The homepage must list every visible article")

        page = (self.root / 'content/zh-hant/index.md').read_text()
        for post in items[:6]:  # the homepage recent-writing module displays six
            self.assertIn(f"blog/{post['slug']}/", page,
                "Each recent article must link to its permanent route")

        featured = HomePostIndex(items).featured
        if featured:
            self.assertIn(f"blog/{featured[0]['slug']}/", page,
                "The lead feature must link to its article")

        # Category indexes must include every visible article in their category.
        for category, route in [('Playbooks', 'playbooks'), ('Toolkit', 'toolkit')]:
            categoryPage = (self.root / f'content/zh-hant/{route}/index.md').read_text()
            for post in items:
                if post['category'] == category:
                    self.assertIn(f"../blog/{post['slug']}/", categoryPage,
                        "Every category article must appear in its index")

    def testHomeGuidesFollowSharedEditorialOrder(self):
        expected=json.loads((self.root/'templates/home_guides.json').read_text(encoding='utf-8'))
        self.assertEqual(len(expected),3,
            "The homepage must have three editorial guides")
        self.renderer.render()
        for locale in self.renderer.locales:
            with self.subTest(locale=locale):
                page=(self.root/'content'/locale/'index.md').read_text(encoding='utf-8')
                section=page.split('id="guides"',1)[1].split('</section>',1)[0]
                links=re.findall(r'<h3><a href="blog/([^/]+)/">',section)
                self.assertEqual(links,expected,
                    "Guide links must retain the shared editorial order")
                for slug in expected:
                    self.assertIn(slug,[p['slug'] for p in self.renderer.readPosts(locale)],
                        "Each guide must reference a visible article")

    def testPlatformSelectionIsPublishedAndChinesePunctuationIsConsistent(self):
        for locale in self.renderer.locales:
            with self.subTest(locale=locale):
                post=self.root/'content'/locale/'blog/posts/2026-12-04-ai-team-platform-selection.md'
                self.assertEqual(meta(post)['status'],'published',
                    "The platform selection article must be published")
                if locale!='en':
                    body=post.read_text(encoding='utf-8').split('---\n',2)[2]
                    self.assertNotRegex(body,r'[、。，；：！？](?:\*\*|</strong>)?[ \t]+(?=[^\s|])',
                        "Chinese punctuation must not introduce unwanted spaces")
                    self.assertEqual(len(re.findall(r'<strong>第[一二三][層层]：',body)),3,
                        "The three platform layers must retain their headings")

    def testToolkitIncludesImportBotAndGitHubInAllLanguages(self):
        self.renderer.render()

        resources = json.loads(
            (self.root / 'templates/toolkit_resources.json').read_text(encoding='utf-8'))
        botURL = 'https://x.ai/bot/LvdHazZLidr0S3JJAdr8e'
        githubURL = 'https://github.com/company-notes/grok-bot-backup'
        self.assertEqual(set(resources), set(self.renderer.locales),
            "Every locale must have toolkit resources")
        for locale in self.renderer.locales:
            with self.subTest(locale=locale):
                page = (self.root / 'content' / locale / 'toolkit/index.md').read_text()
                self.assertIn(botURL, page,
                    "The toolkit must link to the bot import page")
                self.assertIn(githubURL, page,
                    "The toolkit must link to the GitHub repository")
                self.assertIn('../blog/enterprise-mcp/', page,
                    "The toolkit must link to the MCP article")
                self.assertIn(resources[locale]['heading'], page,
                    "The resource section must have a localized heading")
                self.assertIn(resources[locale]['resources'][0]['name'], page,
                    "The resource name must be visible")
                self.assertIn('<div class="cn-toolkit-table-wrap" role="region" tabindex="0"', page,
                    "The table wrapper must be keyboard accessible")
                self.assertIn('<table class="cn-toolkit-table">', page,
                    "Toolkit resources must use the resource table")
                self.assertIn('<colgroup><col class="cn-toolkit-col-tool"><col class="cn-toolkit-col-description"><col class="cn-toolkit-col-links"></colgroup>', page,
                    "The table must retain its three columns")
                self.assertIn('<th scope="col">', page,
                    "Column headings must have accessible scope")
                self.assertIn('<th scope="row" class="cn-toolkit-tool"><div class="cn-toolkit-identity">', page,
                    "Tool names must have row-heading scope")
                self.assertIn('class="cn-toolkit-link-list"', page,
                    "The resource links must remain grouped")
                self.assertIn('class="cn-toolkit-action cn-toolkit-action-primary"', page,
                    "The primary resource action must be distinguishable")
                self.assertEqual(page.count('class="cn-toolkit-action'), 2,
                    "There must be exactly two resource actions")
                self.assertNotIn('<br>', page,
                    "The toolkit table must not use line-break placeholders")
                self.assertIn('src="../assets/toolkit/grok-bot-backup.svg"', page,
                    "The resource illustration must resolve locally")
                self.assertIn('alt="'+resources[locale]['resources'][0]['image_alt']+'"', page,
                    "The resource illustration must have localized alternative text")
                self.assertIn('width="192" height="120"', page,
                    "The illustration must retain its intended dimensions")
                self.assertEqual([link['url'] for link in resources[locale]['resources'][0]['links']],
                                 [botURL, githubURL],
                    "The resource links must preserve their destinations and order")
        sourceSVG=self.root/'shared/assets/toolkit/grok-bot-backup.svg'
        self.assertTrue(sourceSVG.is_file(),
            "The original resource illustration must exist")
        svgRoot=ET.parse(sourceSVG).getroot()
        self.assertEqual(svgRoot.attrib['viewBox'], '0 0 900 560',
            "The illustration must retain its viewBox")
        self.assertEqual(svgRoot.attrib['role'], 'img',
            "The illustration must have an accessible image role")

        css=(self.root/'shared/stylesheets/site.css').read_text(encoding='utf-8')
        self.assertIn('min-width: 800px;', css,
            "The table must retain its minimum width")
        self.assertIn('table-layout: fixed;', css,
            "The table must retain fixed column layout")
        self.assertIn('border: 1.5px solid var(--color-rule);', css,
            "The table border must retain the site rule color")
        self.assertIn('.cn-toolkit-col-links { width: 27%; }', css,
            "The link column must retain its width")
        self.assertIn('a.cn-toolkit-action-primary', css,
            "The primary action style must be present")

    def testOpenwhisprArticleIsPublishedInAllLanguagesWithSanitizedImages(self):
        slug = 'openwhispr-groq-cloudflare-typeless'
        images = ['01-groq-whisper.webp', '02-cloudflare-cleanup.webp',
                  '03-prompt-studio.webp']
        for name in images:
            asset = self.root / 'shared/assets/posts/openwhispr-typeless' / name
            self.assertTrue(asset.is_file(), str(asset))
            self.assertEqual(asset.read_bytes()[:4], b'RIFF',
                "The sanitized illustration must be a RIFF container")
            self.assertEqual(asset.read_bytes()[8:12], b'WEBP',
                "The sanitized illustration must be WebP")
        for locale in self.renderer.locales:
            with self.subTest(locale=locale):
                article = self.root / 'content' / locale / 'blog/posts' / f'2026-10-29-{slug}.md'
                body = article.read_text(encoding='utf-8')
                self.assertIn('status: published', body,
                    "Every translation must remain published")
                self.assertIn('https://github.com/company-notes/dictation-cleaner', body,
                    "The article must link to the dictation cleaner repository")
                # The linked Worker evolves independently; require a concrete version example
                # without tying an editorial test to an obsolete release number.
                self.assertRegex(body, r'"version":\s*"\d+\.\d+\.\d+"',
                    "The example must include a concrete Worker version")
                self.assertEqual(body.count('<!-- more -->'), 1,
                    "The article must contain exactly one excerpt marker")
                self.assertNotIn('佔位', body,
                    "No placeholder text may be published")
                self.assertNotIn('發文前編輯備忘', body,
                    "No editorial notes may be published")
                for image in images:
                    self.assertIn(f'../../assets/posts/openwhispr-typeless/{image}', body,
                        "Every localized article must reference its illustration")

    def testOpenwhisprResultVideoIsEmbeddedAfterTheCostParagraph(self):
        root = self.root / 'shared/assets/posts/openwhispr-typeless'
        video = root / 'My_Typeless.mp4'
        poster = root / 'My_Typeless_poster.jpg'
        self.assertTrue(video.is_file(),
            "The demonstration video must exist")
        self.assertEqual(video.read_bytes()[4:8], b'ftyp',
            "The demonstration video must be an MP4 container")
        self.assertGreater(video.stat().st_size, 100000,
            "The demonstration video must not be an empty placeholder")
        self.assertTrue(poster.is_file(),
            "The video poster must exist")
        self.assertEqual(poster.read_bytes()[:2], bytes([0xff, 0xd8]),
            "The poster must be a JPEG image")
        anchors = {
            'zh-hant': ('因此我就在研究有沒有簡單又便宜的方法。', '最後的成果'),
            'en': ('So I started looking for something simpler and cheaper.', 'The final result'),
            'zh-hans': ('所以我就开始琢磨，有没有简单又便宜的办法。', '最终成果'),
        }
        for locale, (introEnd, caption) in anchors.items():
            with self.subTest(locale=locale):
                path = self.root / 'content' / locale / 'blog/posts/2026-10-29-openwhispr-groq-cloudflare-typeless.md'
                body = path.read_text(encoding='utf-8')
                videoPath = '../../assets/posts/openwhispr-typeless/My_Typeless.mp4'
                posterPath = '../../assets/posts/openwhispr-typeless/My_Typeless_poster.jpg'
                self.assertEqual(body.count('class="cn-post-video"'), 1,
                    "Every translation must embed one video")
                self.assertIn('max-width:520px;margin:1.25rem auto 1.65rem;text-align:center', body,
                    "The video must retain its centered presentation")
                self.assertIn('width="520" height="444"', body,
                    "The video must retain its intrinsic display dimensions")
                self.assertIn('style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;"', body,
                    "The video must remain responsive")
                self.assertIn(f'poster="{posterPath}"', body,
                    "The video must include the local poster")
                self.assertIn(f'<source src="{videoPath}" type="video/mp4">', body,
                    "The video must use the local MP4 source")
                self.assertIn(f'<figcaption>{caption}</figcaption>', body,
                    "The video caption must be localized")
                self.assertLess(body.index(introEnd), body.index('<figure class="cn-post-video"'),
                    "The video must follow the cost paragraph")
                self.assertLess(body.index('</figure>'), body.index('<!-- more -->'),
                    "The video must precede the excerpt marker")
                self.assertIn('controls playsinline preload="metadata"', body,
                    "The video must retain playback controls")
        css=(self.root / 'shared/stylesheets/site.css').read_text(encoding='utf-8')
        self.assertIn('max-width: 520px;', css,
            "The stylesheet must retain the video width")
        self.assertIn('margin: 1.25rem auto 1.65rem;', css,
            "The stylesheet must retain the video margins")

    def testNewPostFeatureAndDraftExclusion(self):
        paths=[]
        try:
            for lang in self.renderer.locales:
                path=self.root/'content'/lang/'blog/posts/2026-10-23-new-tool.md'
                metadata={'title':'Test article','date':'2026-10-23','slug':'new-tool','description':'Test metadata-driven homepage.',
                   'categories':['Toolkit'],'tags':['MCP'],'featured':True,'featured_order':1,
                   'featured_image':'assets/covers/integrations.svg','status':'published'}
                path.write_text('---\n'+yaml.safe_dump(metadata)+'---\n\n# Test article\n\nBody.\n')
                paths.append(path)

            self.renderer.render()
            featuredSlugs = [p['slug'] for p in HomePostIndex(self.renderer.readPosts('en')).featured]
            self.assertIn('new-tool', featuredSlugs,
                "The new featured article must appear in the featured listing")
            self.assertIn('../blog/new-tool/', (self.root/'content/en/toolkit/index.md').read_text(),
                "The new article must appear in its category")
            for path in paths:path.write_text(path.read_text().replace('status: published','status: published\ndraft: true'))
            self.renderer.render()
            self.assertNotIn('blog/new-tool/',(self.root/'content/en/index.md').read_text(),
                "A withdrawn draft must not appear on the homepage")
        finally:
            for path in paths:path.unlink(missing_ok=True)


if __name__=='__main__':unittest.main()
