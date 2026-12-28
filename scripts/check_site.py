"""Check the rendered MkDocs site, including raw HTML links that MkDocs skips."""
from collections import Counter
from csv import DictReader
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

SITE = Path(__file__).resolve().parents[1] / 'site'


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.types = set(), [], Counter()
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        # My Places routes section links by URL fragment.
        if tag == 'section' and attrs.get('data-page'):
            self.ids.add(attrs['data-page'])
        if tag == 'li' and 'data-kind' in attrs:
            self.types[attrs['data-kind']] += 1
        attr = {'a': 'href', 'img': 'src', 'script': 'src', 'iframe': 'src', 'link': 'href'}.get(tag)
        if attr and attrs.get(attr):
            self.links.append(attrs[attr])


def main():
    pages = {f.relative_to(SITE).as_posix(): Page(f.read_text(encoding='utf-8'))
             for f in SITE.rglob('*.html') if f.name != '404.html'}
    problems = []
    for name, page in pages.items():
        for link in page.links:
            url = urlsplit(urljoin('/' + name, link))
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path).lstrip('/')
            target = SITE / path
            if target.is_dir():
                target /= 'index.html'
            key = target.relative_to(SITE).as_posix()
            if not target.is_file():
                problems.append(f'{name} -> {link}: missing file')
            elif url.fragment and key in pages and unquote(url.fragment) not in pages[key].ids:
                problems.append(f'{name} -> {link}: missing anchor')
    if (SITE / 'board').exists() or 'board/' in (SITE / 'search/search_index.json').read_text(encoding='utf-8'):
        problems.append('Excluded board material is in the published site.')
    with (SITE / 'resources/gis-commons.csv').open(encoding='utf-8-sig', newline='') as f:
        entries = list(DictReader(f))
    if not entries or Counter(r['kind'] for r in entries) != pages['resources/index.html'].types:
        problems.append('Directory and CSV resource counts do not match.')
    if problems:
        raise SystemExit('\n'.join(sorted(set(problems))))
    print(f'Checked {len(pages)} pages, {sum(len(p.links) for p in pages.values())} links and assets, '
          f'and {len(entries)} directory entries.')


if __name__ == '__main__':
    main()
