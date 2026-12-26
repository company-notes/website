# Company Notes — Website

[Company Notes](https://company-notes.com/) publishes practical notes on operating a company with AI in Traditional Chinese, English and Simplified Chinese.

**Start here for all article writing, editing, translation and publishing:** [文章編輯與發布指南](docs/editorial-publishing.md). That guide is the single source of truth for editorial policy, metadata, article assets, homepage placement, publication status and the publishing procedure.

## Architecture

[Nuwa CMS](https://github.com/nuwainfo/nuwa-cms) owns the shared Markdown parser, article model and catalog, article indexes, RSS and SEO helpers, and staged site build. Install the immutable revision recorded in [requirements.txt](requirements.txt). Company Notes owns the content, brand, templates, localized routes, editorial policy and deployment.

- [EditorialCatalog.py](scripts/EditorialCatalog.py) supplies the site-specific metadata and cover validation. [check_content.py](scripts/check_content.py) checks translated article identities.
- [SiteConfig.py](scripts/SiteConfig.py) reads site settings from [mkdocs.yml](mkdocs.yml) and [locales.json](templates/locales.json).
- [build_site.py](scripts/build_site.py) orchestrates MkDocs Material, homepage rendering, localized feeds and SEO, using the CMS SiteBuilder. Complete staged output replaces the previous site only after a successful build.
- [render_home.py](scripts/render_home.py) generates homepage and category content from article metadata and templates; [seo_postprocess.py](scripts/seo_postprocess.py) enriches generated head metadata and reconciles sitemaps.
- [SiteFeeds.py](scripts/SiteFeeds.py) adapts localized article catalogs to the shared feed generator.

## Test and deploy

Run from the repository root with Python 3.12, Git with SHA-256 support, Node.js and Chrome available. Git history is used for actual source modification dates; use a full checkout for SEO verification.

```bash
python -m pip install -r requirements.txt -r REQUIREMENTS_TEST.txt
node tests/test_locale_redirect.cjs
node tests/test_radar.cjs
python scripts/build_site.py
python -m unittest discover -s tests -t . -p '*Test.py' -v
python scripts/check_seo.py
```

The build generates the three localized sites under `site/`. The core flow uses Selenium and real Chrome against a local HTTP server serving the compiled site, including desktop/mobile subscription and article navigation. The [reusable validation workflow](.github/workflows/validate.yml) is the authoritative automated acceptance sequence. [pages.yml](.github/workflows/pages.yml) invokes it for pull requests and main; successful main validation uploads the artifact and deploys GitHub Pages.

For local authoring, run `python scripts/build_site.py --prepare-only` and then `python -m mkdocs serve` to preview the default locale. Run `python scripts/build_site.py --validate-only` for source checks alone. Use the full acceptance commands above for release verification.

## Language routing for direct article links

- Traditional Chinese lives at `/`, English at `/en/`, and Simplified Chinese at `/zh-hans/`.
- A visitor entering the unprefixed homepage or a direct article URL is routed to the same path under their saved language preference, or the first of their browser languages that the site has. Nuwa CMS owns this rule, so all Nuwa websites pick the same language. Queries and anchors are preserved.
- Explicit `/en/` and `/zh-hans/` links take precedence over automatic detection. The language menu saves the manual choice in local storage.
- GitHub Pages serves static HTML; the automatic redirect is client-side JavaScript. Search engines without JavaScript see the canonical Traditional Chinese document and alternate-language URLs.

## RSS subscriptions

Each localized site publishes a summary-only RSS 2.0 feed at its own `feed.xml`. Header, footer and HTML discovery metadata point to the current locale. The [editorial guide's publication status table](docs/editorial-publishing.md#發布狀態) defines eligible articles. Titles, summaries and dates come from article frontmatter. Permanent article URLs are used as feed identities; editing a post updates the same item.

## CMS compatibility

The reusable [validation workflow](.github/workflows/validate.yml) runs the same complete website suite for normal Pages publishing and an exact Nuwa CMS candidate. Candidate tests leave the committed CMS pin unchanged and omit deployment and Pages artifact upload. The public CMS release gate and private consumer gate are described in the [CMS compatibility guide](https://github.com/nuwainfo/nuwa-cms/blob/main/README.md#cross-repository-compatibility).
