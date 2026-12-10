"""Derive all magazine home content and topic listings from translated Blog posts."""
from __future__ import annotations
from pathlib import Path
from html import escape
import json
from jinja2 import Environment,FileSystemLoader,select_autoescape
from check_content import ContentValidation
from SiteConfig import SiteConfig
from nuwa_cms import ArticleIndex, PublicationStatus
from EditorialCatalog import EditorialCatalog
ROOT=Path(__file__).resolve().parents[1]
MESSAGES={
'zh-hant':{'review':'AI 初稿 · 待人工校稿','field':'實戰日誌','playbooks':'方法論','toolkit':'工具箱','empty':'文章整理中','index':'文章由 Blog 分類自動整理；待校稿內容尚未經過人工驗證。'},
'en':{'review':'AI draft · Review pending','field':'Field notes','playbooks':'Playbooks','toolkit':'Toolkit','empty':'More articles coming','index':'Articles are grouped automatically from Blog categories. Drafts marked for review have not been verified.'},
'zh-hans':{'review':'AI 初稿 · 待人工审核','field':'实战日志','playbooks':'方法论','toolkit':'工具箱','empty':'文章整理中','index':'文章根据 Blog 分类自动整理；待审核内容尚未经人工验证。'}
}
class HomePostIndex(ArticleIndex):
    def __init__(self, posts):
        super().__init__(posts, articleOf=lambda post: post['sourceArticle'])



class HomeRenderer:
    def __init__(self, root: Path):
        self.root = root
        self.locales = tuple(SiteConfig(root).locales)

    def readPosts(self, locale):
        posts = []
        catalog = EditorialCatalog(self.root, locale)

        for article in ArticleIndex(catalog.readArticles()).recent:
            data = article.metadata
            day = article.publishedDate.isoformat()
            category = article.categories[0]
            categoryLabel = {
                'Field Notes': MESSAGES[locale]['field'],
                'Playbooks': MESSAGES[locale]['playbooks'],
                'Toolkit': MESSAGES[locale]['toolkit']
            }[category]
            posts.append(dict(
                sourceArticle=article, title=str(data['title']), date_iso=day, date_display=day.replace('-', '.'),
                href=article.route, image=data['featured_image'],
                image_alt=data.get('featured_image_alt', data['title']),
                excerpt=str(data['description']).strip(), category=category,
                category_label=categoryLabel, featured=article.isFeatured,
                featured_order=article.featuredOrder,
                review=article.status == PublicationStatus.REVIEW, slug=data['slug']
            ))

        return posts


    def _renderCategoryPages(self, locale, index):
        msg=MESSAGES[locale];root=self.root/'content'/locale

        for category,dest,key in [('Playbooks','playbooks/index.md','playbooks'),('Toolkit','toolkit/index.md','toolkit')]:
            entries = index.inCategory(category)

            lines=['---',f'title: {msg[key]}','---','',f'# {msg[key]}','',msg['index'],'']
            if category=='Toolkit':
                resources=json.loads((self.root/'templates'/'toolkit_resources.json').read_text(encoding='utf-8'))[locale]
                columns=resources['columns']
                lines += [
                    f'## {resources["heading"]}', '',
                    '<div class="cn-toolkit-table-wrap" role="region" tabindex="0" aria-label="'+escape(resources['heading'], quote=True)+'">',
                    '<table class="cn-toolkit-table">',
                    '<colgroup><col class="cn-toolkit-col-tool"><col class="cn-toolkit-col-description"><col class="cn-toolkit-col-links"></colgroup>',
                    '<thead><tr>'+''.join(f'<th scope="col">{escape(label)}</th>' for label in columns)+'</tr></thead>',
                    '<tbody>',
                ]
                for item in resources['resources']:
                    image=f'../{item["image"]}'
                    linkNodes=[]
                    for linkIndex, link in enumerate(item['links']):
                        variant=' cn-toolkit-action-primary' if linkIndex==0 else ''
                        linkNodes.append(
                            f'<a class="cn-toolkit-action{variant}" href="{escape(link["url"], quote=True)}" rel="noopener noreferrer">'
                            f'{escape(link["label"])} <span aria-hidden="true">↗</span></a>'
                        )
                    lines += [
                        '<tr>',
                        f'<th scope="row" class="cn-toolkit-tool"><div class="cn-toolkit-identity">'
                        f'<img src="{escape(image, quote=True)}" alt="{escape(item["image_alt"], quote=True)}" width="192" height="120" loading="lazy">'
                        f'<strong>{escape(item["name"])}</strong></div></th>',
                        f'<td class="cn-toolkit-description"><p>{escape(item["description"])}</p></td>',
                        f'<td class="cn-toolkit-links"><div class="cn-toolkit-link-list">{"".join(linkNodes)}</div></td>',
                        '</tr>',
                    ]
                lines += ['</tbody></table></div>', '', f'## {resources["articles_heading"]}', '']
            if entries:
                for p in entries:
                    badge=f' — **{msg["review"]}**' if p['review'] else ''
                    level='###' if category=='Toolkit' else '##'
                    lines += [f'{level} [{p["title"]}](../blog/{p["slug"]}/)','',p['excerpt']+badge,'']
            else:lines += [msg['empty'],'']
            (root/dest).write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8')
    def render(self):
        ContentValidation(self.root).validate()

        env=Environment(loader=FileSystemLoader(str(self.root/'templates')),autoescape=select_autoescape(default=True))
        template=env.get_template('home.html.j2')

        copy=json.loads((self.root/'templates/homepages.json').read_text(encoding='utf-8'))
        guideSlugs=json.loads((self.root/'templates/home_guides.json').read_text(encoding='utf-8'))
        if not isinstance(guideSlugs,list) or len(guideSlugs)!=3 or len(set(guideSlugs))!=3:
            raise ValueError('home_guides.json must contain three distinct article slugs')
        for locale in self.locales:
            posts = self.readPosts(locale)
            index = HomePostIndex(posts)
            feat = index.featured
            lead=feat[0] if feat else (posts[0] if posts else None)

            rail=[p for p in feat if lead and p['slug']!=lead['slug']][:2]
            if len(rail)<2:rail += [p for p in posts if (not lead or p['slug']!=lead['slug']) and p not in rail][:2-len(rail)]

            bySlug={p['slug']:p for p in posts}
            missing=[slug for slug in guideSlugs if slug not in bySlug]
            if missing:
                raise ValueError(f'{locale}: home guide articles missing or private: {missing}')
            guides=[bySlug[slug] for slug in guideSlugs]

            carousel=[dict(kind=p['category_label'],title=p['title'],excerpt=p['excerpt'],href=p['href'],review=p['review']) for p in feat[:5]]
            params={**copy[locale],'review_label':MESSAGES[locale]['review'],'no_articles':MESSAGES[locale]['empty']}
            content=template.render(**params,featured=lead,rail=rail,guides=guides,posts=posts[:6],carousel_items=carousel)
            (self.root/'content'/locale/'index.md').write_text(content.rstrip()+'\n',encoding='utf-8')
            self._renderCategoryPages(locale, index)

            print(f'{locale}: {len(posts)} published/review posts, {len(feat)} featured')


if __name__ == '__main__':
    HomeRenderer(ROOT).render()
