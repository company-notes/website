/* Expose the current document's RSS discovery link in the header. */
class RSSHeaderLink {
  constructor(document) {
    this.document = document;
  }

  mount() {
    const feed = this.document.querySelector('link[rel="alternate"][type="application/rss+xml"]');
    const header = this.document.querySelector('.md-header__inner');
    if (!feed || !header || this.document.getElementById('cn-rss-link')) {
      return;
    }

    const link = this.document.createElement('a');
    link.id = 'cn-rss-link';
    link.className = 'md-header__button md-icon cn-rss-link';
    link.href = feed.href;
    link.title = feed.title;
    link.setAttribute('aria-label', feed.title);
    link.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M5 3a2 2 0 0 0 0 4c6.63 0 12 5.37 12 12a2 2 0 1 0 4 0C21 10.16 13.84 3 5 3Zm0 7a2 2 0 0 0 0 4 5 5 0 0 1 5 5 2 2 0 1 0 4 0 9 9 0 0 0-9-9Zm0 7a2 2 0 1 0 0 4 2 2 0 0 0 0-4Z"/></svg>';

    const search = header.querySelector('.md-search') || header.querySelector('.md-source');
    header.insertBefore(link, search || null);
  }
}

document.addEventListener('DOMContentLoaded', () => {
  new RSSHeaderLink(document).mount();
}, { once: true });
