import re
import json

with open('icon.js', 'r', encoding='utf-8') as f:
    content = f.read()

m = re.search(r'`(.+)`', content, re.DOTALL)
svg_content = m.group(1)
ids = re.findall(r'<symbol id="([^"]+)"', svg_content)

html = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SiYuan v3.6.5 Material Icons — ''' + str(len(ids)) + r''' icons</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { background: #f5f6fa; color: #333; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; padding: 24px; }
h1 { color: #222; font-size: 20px; margin-bottom: 4px; }
.sub { color: #888; font-size: 13px; margin-bottom: 20px; }
.controls { display: flex; gap: 10px; margin-bottom: 20px; flex-wrap: wrap; }
.controls input { flex: 1; min-width: 200px; padding: 8px 12px; border: 1px solid #ddd; border-radius: 6px; background: #fff; color: #333; font-size: 14px; outline: none; }
.controls input:focus { border-color: #5b6abf; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(100px, 1fr)); gap: 10px; }
.card { display: flex; flex-direction: column; align-items: center; padding: 14px 8px 10px; background: #fff; border-radius: 8px; cursor: pointer; transition: background .15s, box-shadow .15s; border: 1px solid #eee; }
.card:hover { background: #f0f1ff; box-shadow: 0 2px 8px rgba(91,106,191,.12); }
.card svg { width: 36px; height: 36px; fill: #444; margin-bottom: 6px; pointer-events: none; }
.card .label { font-size: 11px; color: #999; text-align: center; word-break: break-all; }
.toast { position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #333; color: #fff; padding: 10px 20px; border-radius: 6px; font-size: 13px; opacity: 0; transition: opacity .2s; pointer-events: none; z-index: 99; }
.toast.show { opacity: 1; }
.hidden { display: none; }
</style>
</head>
<body>
<h1>SiYuan v3.6.5 Material Icons</h1>
<p class="sub">''' + str(len(ids)) + r''' icons &nbsp;|&nbsp; 32×32 viewBox &nbsp;|&nbsp; solid fill style &nbsp;|&nbsp; Click icon to copy name</p>
<div class="controls">
  <input type="text" id="search" placeholder="Search icons...">
</div>
<div class="grid" id="grid"></div>
<div class="toast" id="toast"></div>
''' + svg_content + r'''
<script>
const ids = ''' + json.dumps(ids) + r''';
const grid = document.getElementById('grid');
const search = document.getElementById('search');
const toast = document.getElementById('toast');

function render(filter) {
  grid.innerHTML = '';
  const re = filter ? new RegExp(filter.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'i') : null;
  for (const id of ids) {
    if (re && !re.test(id)) continue;
    const card = document.createElement('div');
    card.className = 'card';
    card.title = id;
    card.onclick = () => {
      navigator.clipboard.writeText('#' + id).then(() => {
        toast.textContent = 'Copied: #' + id;
        toast.classList.add('show');
        setTimeout(() => toast.classList.remove('show'), 1500);
      });
    };
    card.innerHTML = '<svg><use href="#' + id + '"/></svg><span class="label">' + id.replace('icon', '') + '</span>';
    grid.appendChild(card);
  }
}

search.addEventListener('input', () => render(search.value));
render();
</script>
</body>
</html>'''

with open('icons-preview.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'OK: icons-preview.html written with {len(ids)} icons')
