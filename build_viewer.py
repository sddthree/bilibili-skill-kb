"""
生成B站技能知识库的可视化HTML浏览页面
"""
import json
import os
import re
import html

BASE = "D:/hanako/技能掌握"
CARDS_DIR = os.path.join(BASE, "cards")

# 读取所有卡片的frontmatter和内容
cards_data = []
for fname in sorted(os.listdir(CARDS_DIR)):
    if not fname.endswith(".md"):
        continue
    fpath = os.path.join(CARDS_DIR, fname)
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 解析frontmatter
    fm = {}
    body = content
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().split("\n"):
                line = line.strip()
                if ":" in line:
                    key, _, val = line.partition(":")
                    key = key.strip()
                    val = val.strip().strip('"')
                    fm[key] = val
            body = parts[2].strip()
    
    # 提取GitHub链接
    gh_links = re.findall(r'(https?://github\.com/[\w\-./]+)', body)
    
    # 提取"一句话"
    one_liner = ""
    m = re.search(r'\*\*一句话\*\*[：:]\s*(.+?)(?:\n|$)', body)
    if m:
        one_liner = m.group(1).strip()
    
    # 提取适用场景
    scenarios = ""
    m = re.search(r'## 适用场景\n\n(.+?)(?:\n##|\n---|\Z)', body, re.DOTALL)
    if m:
        scenarios = m.group(1).strip()
    
    # 提取核心内容
    core = ""
    m = re.search(r'## 核心内容\n\n(.+?)(?:\n##|\n---|\Z)', body, re.DOTALL)
    if m:
        core = m.group(1).strip()
    
    # 提取关键限制
    limits = ""
    m = re.search(r'## 关键限制\n\n(.+?)(?:\n##|\n---|\Z)', body, re.DOTALL)
    if m:
        limits = m.group(1).strip()
    
    cards_data.append({
        "id": fm.get("id", ""),
        "title": fm.get("title", ""),
        "author": fm.get("author", ""),
        "date": fm.get("date", ""),
        "duration_s": int(fm.get("duration_s", 0)),
        "tags": fm.get("tags", "[]"),
        "source_url": fm.get("source_url", ""),
        "one_liner": one_liner,
        "github_links": gh_links,
        "core": core,
        "scenarios": scenarios,
        "limits": limits,
        "body": body
    })

# 生成HTML
html_out = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>技能知识库 · 技能包</title>
<style>
/* === Reset & Base === */
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ font-size: 16px; }}
body {{
    font-family: 'EB Garamond','Noto Serif SC','Source Han Serif SC','Songti SC','STSong','SimSun',serif;
    background: #F8F4ED; color: #3B3D3F; line-height: 1.7;
    min-height: 100vh;
}}

/* === Header === */
header {{
    padding: 40px 24px 24px;
    max-width: 1200px; margin: 0 auto;
}}
header h1 {{
    font-size: 2.2rem; font-weight: 500; color: #3B3D3F;
    letter-spacing: .01em; margin-bottom: 4px;
}}
header .sub {{
    color: #8E9196; font-size: .95rem;
}}
.stats {{
    display: flex; gap: 24px; margin-top: 16px;
    font-size: .85rem; color: #6B6F73;
}}
.stats span {{ color: #537D96; font-weight: 500; }}

/* === Toolbar === */
.toolbar {{
    max-width: 1200px; margin: 0 auto 24px; padding: 0 24px;
    display: flex; gap: 12px; flex-wrap: wrap; align-items: center;
}}
.search-box {{
    flex: 1; min-width: 200px; max-width: 400px;
    padding: 8px 14px; border: 1px solid rgba(122,96,88,.18);
    border-radius: 4px; background: #FCFAF5; font-family: inherit;
    font-size: .9rem; color: #3B3D3F; outline: none;
    transition: border-color .15s;
}}
.search-box:focus {{ border-color: #537D96; }}
.search-box::placeholder {{ color: #8E9196; }}

.tag-filter {{
    display: flex; gap: 6px; flex-wrap: wrap;
}}
.tag-chip {{
    padding: 3px 10px; font-size: .78rem; font-weight: 500;
    border-radius: 4px; background: rgba(83,125,150,.08); color: #456A80;
    cursor: pointer; border: 1px solid transparent;
    transition: all .15s; user-select: none;
    font-family: system-ui,-apple-system,'PingFang SC',sans-serif;
}}
.tag-chip:hover {{ background: rgba(83,125,150,.16); }}
.tag-chip.active {{
    background: #537D96; color: #FCFAF5; border-color: #537D96;
}}

/* === Grid === */
.grid {{
    max-width: 1200px; margin: 0 auto; padding: 0 24px 60px;
    display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
    gap: 16px;
}}

/* === Card === */
.card {{
    background: #FCFAF5; border: 1px solid rgba(122,96,88,.18);
    border-radius: 4px; padding: 20px 22px;
    cursor: pointer; transition: box-shadow .2s, border-color .2s;
    display: flex; flex-direction: column; gap: 10px;
}}
.card:hover {{
    box-shadow: 0 1px 4px rgba(59,61,63,.09);
    border-color: rgba(83,125,150,.25);
}}

.card-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }}
.card-title {{
    font-size: 1.05rem; font-weight: 500; color: #3B3D3F;
    line-height: 1.5; letter-spacing: .005em; flex: 1;
}}
.card-bvid {{
    font-family: 'JetBrains Mono',ui-monospace,monospace;
    font-size: .7rem; color: #8E9196; white-space: nowrap;
    padding-top: 3px;
}}

.card-meta {{
    font-size: .78rem; color: #8E9196;
    font-family: system-ui,-apple-system,'PingFang SC',sans-serif;
    display: flex; gap: 12px;
}}

.card-one-liner {{
    font-size: .88rem; color: #6B6F73; line-height: 1.65;
    display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
    overflow: hidden;
}}

.card-tags {{
    display: flex; gap: 4px; flex-wrap: wrap;
}}
.card-tags .tag {{
    display: inline-flex; padding: 2px 7px; font-size: .7rem; font-weight: 500;
    border-radius: 4px; background: rgba(83,125,150,.06); color: #6B6F73;
    font-family: system-ui,-apple-system,'PingFang SC',sans-serif;
}}

.card-gh {{
    display: flex; gap: 6px; flex-wrap: wrap; align-items: center;
}}
.card-gh a {{
    font-size: .78rem; color: #537D96; text-decoration: underline;
    text-decoration-thickness: 1px; text-underline-offset: 2px;
    text-decoration-color: rgba(83,125,150,.4);
    font-family: 'JetBrains Mono',ui-monospace,monospace;
    max-width: 250px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}}
.card-gh a:hover {{ color: #456A80; text-decoration-color: currentColor; }}

/* === Expanded Detail === */
.card.expanded {{
    cursor: default; grid-column: 1 / -1; max-width: 100%;
    padding: 28px 32px;
}}
.card.expanded .card-one-liner {{ -webkit-line-clamp: unset; }}
.card.expanded .card-title {{ font-size: 1.35rem; border-bottom: 1px solid rgba(122,96,88,.18); padding-bottom: 12px; }}

.detail-section {{
    margin-top: 16px;
}}
.detail-section h3 {{
    font-size: .95rem; font-weight: 500; color: #537D96;
    margin-bottom: 8px; letter-spacing: .005em;
}}
.detail-section p, .detail-section li {{
    font-size: .9rem; color: #3B3D3F; line-height: 1.75;
}}
.detail-section ul {{ list-style: none; padding: 0; }}
.detail-section li::before {{ content: '— '; color: #8E9196; }}
.detail-section li {{ margin: 3px 0; }}

.detail-section blockquote {{
    border-left: 2px solid #537D96; padding: 4px 0 4px 12px;
    color: #6B6F73; font-style: italic; margin: 6px 0;
}}

.empty-state {{
    grid-column: 1 / -1; text-align: center; padding: 60px 24px;
    color: #8E9196; font-size: .95rem;
}}
.close-btn {{
    font-family: system-ui,sans-serif; font-size: .8rem; color: #8E9196;
    cursor: pointer; padding: 4px 10px; border: 1px solid rgba(122,96,88,.18);
    border-radius: 4px; background: transparent; transition: all .15s;
    align-self: flex-end;
}}
.close-btn:hover {{ color: #537D96; border-color: #537D96; }}

/* === Responsive === */
@media (max-width: 880px) {{
    .grid {{ grid-template-columns: 1fr; }}
    header h1 {{ font-size: 1.6rem; }}
}}
</style>
</head>
<body>

<header>
    <h1>技能知识库</h1>
    <p class="sub">B站收藏夹 · 技能包 · 23个视频</p>
    <div class="stats">
        <div>📦 <span>{len(cards_data)}</span> 张技能卡片</div>
        <div>⭐ <span>{sum(1 for c in cards_data if c['github_links'])}</span> 个含GitHub链接</div>
        <div>🔗 <span>{sum(len(c['github_links']) for c in cards_data)}</span> 个开源仓库</div>
    </div>
</header>

<div class="toolbar">
    <input type="text" class="search-box" placeholder="搜索技能标题、作者、描述…" oninput="filterCards()" id="searchInput">
    <div class="tag-filter" id="tagFilter"></div>
</div>

<div class="grid" id="cardGrid"></div>

<script>
const cardsData = {json.dumps(cards_data, ensure_ascii=False)};

let activeTag = null;

// 收集所有标签
function getAllTags() {{
    const tagSet = new Set();
    cardsData.forEach(c => {{
        try {{
            const tags = JSON.parse(c.tags.replace(/'/g, '"'));
            tags.forEach(t => tagSet.add(t));
        }} catch(e) {{}}
    }});
    return [...tagSet].sort();
}}

function renderTagFilters() {{
    const container = document.getElementById('tagFilter');
    const tags = getAllTags();
    container.innerHTML = tags.map(t =>
        `<span class="tag-chip" onclick="toggleTag('${{t}}', this)">${{t}}</span>`
    ).join('');
}}

function toggleTag(tag, el) {{
    if (activeTag === tag) {{
        activeTag = null;
        el.classList.remove('active');
    }} else {{
        document.querySelectorAll('.tag-chip').forEach(c => c.classList.remove('active'));
        activeTag = tag;
        el.classList.add('active');
    }}
    filterCards();
}}

function filterCards() {{
    const query = document.getElementById('searchInput').value.toLowerCase();
    const filtered = cardsData.filter(c => {{
        const matchSearch = !query ||
            c.title.toLowerCase().includes(query) ||
            c.author.toLowerCase().includes(query) ||
            c.one_liner.toLowerCase().includes(query) ||
            c.core.toLowerCase().includes(query);
        const matchTag = !activeTag || c.tags.includes(activeTag);
        return matchSearch && matchTag;
    }});
    renderCards(filtered);
}}

function renderCards(cards) {{
    const grid = document.getElementById('cardGrid');
    if (cards.length === 0) {{
        grid.innerHTML = '<div class="empty-state">没有找到匹配的技能卡片</div>';
        return;
    }}
    grid.innerHTML = cards.map((c, i) => {{
        let tags = [];
        try {{ tags = JSON.parse(c.tags.replace(/'/g, '"')); }} catch(e) {{}}
        const ghHtml = c.github_links.map(gh => {{
            const short = gh.replace('https://github.com/', '');
            return `<a href="${{gh}}" target="_blank" onclick="event.stopPropagation()" title="${{gh}}">${{short}}</a>`;
        }}).join('');
        const dur = c.duration_s ? `${{Math.floor(c.duration_s/60)}}′${{c.duration_s%60}}″` : '';
        return `
        <div class="card" onclick="toggleCard(this, ${{i}})" data-idx="${{i}}">
            <div class="card-top">
                <div class="card-title">${{c.title}}</div>
                <div class="card-bvid">${{c.id}}</div>
            </div>
            <div class="card-meta">
                <span>${{c.author}}</span>
                <span>${{c.date}}</span>
                ${{dur ? `<span>${{dur}}</span>` : ''}}
            </div>
            ${{c.one_liner ? `<div class="card-one-liner">${{c.one_liner}}</div>` : ''}}
            ${{tags.length ? `<div class="card-tags">${{tags.map(t => `<span class="tag">${{t}}</span>`).join('')}}</div>` : ''}}
            ${{ghHtml ? `<div class="card-gh">${{ghHtml}}</div>` : ''}}
        </div>`;
    }}).join('');
}}

function toggleCard(el, idx) {{
    if (el.classList.contains('expanded')) {{
        el.classList.remove('expanded');
        el.innerHTML = el._collapsedHTML;
        el.onclick = function() {{ toggleCard(el, idx); }};
        return;
    }}
    const c = cardsData.find(cd => cd.id === el.querySelector('.card-bvid').textContent.trim());
    if (!c) return;
    el._collapsedHTML = el.innerHTML;
    
    const tags = (() => {{ try {{ return JSON.parse(c.tags.replace(/'/g, '"')); }} catch(e) {{ return []; }} }})();
    const ghHtml = c.github_links.map(gh =>
        `<li><a href="${{gh}}" target="_blank">${{gh}}</a></li>`
    ).join('');
    const coreHtml = c.core ?
        `<div class="detail-section"><h3>核心内容</h3><ul>${{c.core.split('\\n').filter(l => l.trim()).map(l => `<li>${{l.replace(/^\\d+\\.\\s*/, '').replace(/^\\*\\*/, '').replace(/\\*\\*$/, '').replace(/^\\-\\s*/, '')}}</li>`).join('')}}</ul></div>` : '';
    const scenarioHtml = c.scenarios ?
        `<div class="detail-section"><h3>适用场景</h3><ul>${{c.scenarios.split('\\n').filter(l => l.trim()).map(l => `<li>${{l.replace(/^\\-\\s*/, '')}}</li>`).join('')}}</ul></div>` : '';
    const limitHtml = c.limits ?
        `<div class="detail-section"><h3>关键限制</h3><ul>${{c.limits.split('\\n').filter(l => l.trim()).map(l => `<li>${{l.replace(/^\\-\\s*/, '')}}</li>`).join('')}}</ul></div>` : '';
    
    let sourceLink = '';
    if (c.source_url) {{
        sourceLink = `<a href="${{c.source_url}}" target="_blank" style="font-size:.85rem;display:inline-block;margin-top:4px;">在B站查看 →</a>`;
    }}
    
    el.classList.add('expanded');
    el.innerHTML = `
        <div class="card-top">
            <div class="card-title">${{c.title}}</div>
            <button class="close-btn" onclick="event.stopPropagation(); collapseCard(this.parentElement.parentElement, '${{c.id}}')">收起</button>
        </div>
        <div class="card-meta">
            <span>${{c.author}}</span>
            <span>${{c.date}}</span>
            <span>${{Math.floor(c.duration_s/60)}}′${{c.duration_s%60}}″</span>
            <span>${{c.id}}</span>
        </div>
        ${{c.one_liner ? `<div class="card-one-liner" style="-webkit-line-clamp:unset;">${{c.one_liner}}</div>` : ''}}
        ${{tags.length ? `<div class="card-tags">${{tags.map(t => `<span class="tag">${{t}}</span>`).join('')}}</div>` : ''}}
        ${{sourceLink}}
        ${{coreHtml}}
        ${{ghHtml ? `<div class="detail-section"><h3>开源链接</h3><ul>${{ghHtml}}</ul></div>` : ''}}
        ${{scenarioHtml}}
        ${{limitHtml}}
    `;
    el.onclick = null;
}}

function collapseCard(el, id) {{
    el.classList.remove('expanded');
    el.innerHTML = el._collapsedHTML;
    el.onclick = function() {{ toggleCard(el, parseInt(el.dataset.idx)); }};
}}

// Init
renderTagFilters();
renderCards(cardsData);
</script>

</body>
</html>"""

out_path = os.path.join(BASE, "技能知识库.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print(f"HTML已生成: {out_path}")
print(f"共 {len(cards_data)} 张卡片, {sum(len(c['github_links']) for c in cards_data)} 个GitHub链接")
