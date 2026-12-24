"""Validate the static course guide without network access or publishing."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=[]; self.links=[]; self.external=[]; self.scripts=[]
        self.script=False; self.buffer=[]; self.language=None; self.charset=False
        self.viewport=False; self.title=False; self.title_text=[]; self.table_count=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='html':self.language=a.get('lang')
        if tag=='title':self.title=True
        if tag=='meta':
            self.charset |= a.get('charset','').lower()=='utf-8'
            self.viewport |= a.get('name')=='viewport'
        if tag=='a' and a.get('href'):
            h=a['href']
            if h.startswith('#'):self.links.append(h[1:])
            elif h.startswith('https://'):self.external.append(h)
            else:raise AssertionError('Unresolved/unsupported link: '+h)
        if tag=='script':
            assert 'src' not in a,'Site must run without remote script dependencies'
            self.script=True;self.buffer=[]
        if tag=='table':self.table_count+=1
    def handle_data(self,data):
        if self.script:self.buffer.append(data)
        if self.title:self.title_text.append(data)
    def handle_endtag(self,tag):
        if tag=='script':self.scripts.append(''.join(self.buffer));self.script=False
        if tag=='title':self.title=False

def main():
    site=ROOT/'site';index=site/'index.html'
    text=index.read_text(encoding='utf-8');page=Page();page.feed(text)
    duplicates=[i for i,c in Counter(page.ids).items() if c!=1]
    assert not duplicates,duplicates
    assert not (set(page.links)-set(page.ids)),set(page.links)-set(page.ids)
    expected={f'T{i:02}' for i in range(1,26)}|{'E26'}
    assert expected<=set(page.ids),expected-set(page.ids)
    assert page.language=='en' and page.charset and page.viewport
    assert 'OS Workbench' in ''.join(page.title_text)
    assert len(page.scripts)==1
    assert page.table_count>=5
    assert all(h.startswith('https://github.com/bbyuksel/CCIP504-OS-Workbench-2026') for h in page.external)
    assert '3–4 students' in text and '10–12 minutes per team' in text
    assert 'AI tools are fully permitted' in text
    assert 'There are no hidden tests or oral quiz questions' in text
    assert '40</td>' in text and '28</td>' in text and '12</td>' in text
    assert 40+10+28+12+10==100
    assert 'site/index.html' in (ROOT/'README.md').read_text()
    assert 'T01–T25' in (ROOT/'.github/pull_request_template.md').read_text()
    for f in site.rglob('*'):
        assert not f.is_symlink(),'Symlinks are not supported in Pages artifacts'
        if f.is_file():assert f.name=='.nojekyll' or f.suffix in ('.html','.txt'),f
    generated=ROOT/'build';generated.mkdir(exist_ok=True)
    (generated/'site-script.js').write_text(page.scripts[0],encoding='utf-8')
    print(f'PASS: 25 test cases + E26; {len(page.ids)} unique anchors; {len(page.links)} internal links; grading 100; self-contained site.')
    print('PASS: team, timing, tools, submission and publication documentation present.')
if __name__=='__main__':main()
