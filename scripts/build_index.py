"""Build the static catalog and article navigation with Python's standard library."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
categories = {item['id']: item for item in data['categories']}
articles = sorted(data['articles'], key=lambda item: item['date'], reverse=True)
assert len(categories) == len(data['categories']), 'Duplicate category ID'
assert len({a['path'] for a in articles}) == len(articles), 'Duplicate article path'
for item in articles:
    assert item['category'] in categories, 'Unknown category'
    assert re.fullmatch(r'[a-z0-9-]+\.html', item['path']), 'Use a stable root-level HTML path'
    assert item['path'] != 'index.html', 'index.html is reserved for the directory'
    assert (ROOT / item['path']).is_file(), f"Missing article: {item['path']}"

e = html.escape
counts = {key: sum(a['category'] == key for a in articles) for key in categories}
buttons = [f'<button class="category-btn" type="button" data-category="all" aria-pressed="true"><span>全部文章</span><small>{len(articles)}</small></button>']
for key, item in categories.items():
    buttons.append(f'<button class="category-btn" type="button" data-category="{e(key)}" aria-pressed="false"><span>{e(item["name"])}</span><small>{counts[key]}</small></button>')

cards = []
for i, item in enumerate(articles, 1):
    category = categories[item['category']]['name']
    search = ' '.join([item['title'], item.get('subtitle',''), item['description'], category, item['type'], *item.get('tags',[])]).lower()
    tags = ''.join(f'<span>{e(tag)}</span>' for tag in item.get('tags', []))
    cards.append(f'''<article class="article-card" data-category="{e(item['category'])}" data-search="{e(search, quote=True)}">
<a class="card-link" href="./{e(item['path'])}" aria-label="阅读：{e(item['title'])}"><div class="card-number" aria-hidden="true">{i:02}</div><div>
<div class="card-top"><span class="kind">{e(item['type'])}</span><span class="card-category">{e(category)}</span></div>
<h3>{e(item['title'])}</h3><p class="subtitle">{e(item.get('subtitle',''))}</p><p class="description">{e(item['description'])}</p>
<div class="tags">{tags}</div><div class="card-footer"><div class="card-meta"><time datetime="{e(item['date'])}">{e(item['date'].replace('-','.'))}</time><span>{e(item['reading'])}</span></div><span class="read-more">阅读全文<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 10h13M10 4l6 6-6 6"/></svg></span></div>
</div></a></article>''')

replacements = {
    '@@TOTAL@@': str(len(articles)),
    '@@CATEGORY_COUNT@@': str(len(categories)),
    '@@CATEGORY_BUTTONS@@': '\n'.join(buttons),
    '@@ARTICLE_CARDS@@': '\n'.join(cards),
    '@@LATEST_DATE@@': max((a['date'] for a in articles), default='').replace('-', '.'),
    '@@CATALOG_JSON@@': json.dumps(data, ensure_ascii=False).replace('<', '\\u003c'),
}
output = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
for old, new in replacements.items():
    output = output.replace(old, new)
assert '@@' not in output, 'Unresolved template placeholder'
(ROOT / 'index.html').write_text(output, encoding='utf-8')

for item in articles:
    path = ROOT / item['path']
    source = path.read_text(encoding='utf-8')
    links = [
        '<a href="./">← 返回首页</a>',
        f'<a href="./?category={e(item["category"])}">{e(categories[item["category"]]["name"])}</a>',
        f'<a href="./{e(item["path"])}" aria-current="page">{e(item["title"])}</a>',
    ]
    nav = '<div class="research-collection" role="navigation" aria-label="研究笔记文章目录"><strong>研究笔记 · 文章目录</strong><div class="research-links">' + ''.join(links) + '</div></div>'
    pattern = r'<div class="research-collection"[^>]*>.*?</div></div>'
    # Current articles contain the shared navigation CSS and a two-level wrapper.
    # New articles without it receive a small standalone navigation style.
    if re.search(pattern, source, flags=re.S):
        source = re.sub(pattern, lambda _: nav, source, count=1, flags=re.S)
    else:
        style = '<style>.research-collection{padding:16px 24px;margin:16px auto;max-width:1100px;border:1px solid #dce4db;border-radius:8px;background:var(--paper,#fffefb);color:var(--ink,#203b35);font:14px/1.7 system-ui,sans-serif}.research-collection strong{display:block;margin-bottom:6px}.research-links{display:flex;gap:8px 20px;flex-wrap:wrap}.research-links a{color:var(--teal,#176b58)}@media print{.research-collection{display:none}}</style>'
        source = source.replace('</head>', style + '</head>', 1)
        source = re.sub(r'(<body\b[^>]*>)', lambda m: m.group(1) + nav, source, count=1)
    path.write_text(source, encoding='utf-8')
print(f'Built index for {len(articles)} articles across {len(categories)} categories.')
