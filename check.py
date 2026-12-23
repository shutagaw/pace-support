"""公開前にナビゲーション、問い合わせ導線とモバイル表示設定を検証する。"""
from html.parser import HTMLParser
from pathlib import Path

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.viewport = [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a':
            self.links.append(a.get('href',''))
        if tag == 'meta' and a.get('name') == 'viewport':
            self.viewport = 'width=device-width' in a.get('content','')

if __name__ == '__main__':
    page = Check()
    page.feed(Path(__file__).with_name('index.html').read_text(encoding='utf-8'))
    assert page.viewport and len(page.ids) == len(set(page.ids))
    assert {'privacy','contact','backup'} <= set(page.ids)
    assert all(url[1:] in page.ids for url in page.links if url.startswith('#'))
    assert any(url.startswith('mailto:') and '@' in url for url in page.links)
    print('Support links and viewport passed')
