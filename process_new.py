"""转录2个新视频 + 生成卡片 + 更新索引"""
import subprocess, sys, os, json, re
from datetime import datetime

RAW = 'D:/hanako/技能掌握/raw'
CARDS = 'D:/hanako/技能掌握/cards'
new_bvids = ['BV1uc9WBEEww', 'BV1HnEc6WEuX']

# 转录
for bvid in new_bvids:
    mp3 = os.path.join(RAW, bvid, f'{bvid}.mp3')
    txt = os.path.join(RAW, bvid, f'{bvid}.txt')
    if os.path.exists(mp3) and not os.path.exists(txt):
        print(f'转录 [{bvid}]...')
        r = subprocess.run([sys.executable, '-m', 'whisper', mp3,
            '--language', 'Chinese', '--model', 'tiny',
            '--output_dir', os.path.join(RAW, bvid),
            '--output_format', 'txt'],
            capture_output=True, text=True, timeout=300)
        ok = os.path.exists(txt)
        print(f'  {"OK" if ok else "FAIL"}')
    else:
        print(f'转录 [{bvid}]: (跳过)')

# 生成卡片
for bvid in new_bvids:
    sp = os.path.join(RAW, bvid, 'source.json')
    with open(sp, 'r', encoding='utf-8') as f:
        info = json.load(f)
    
    title = info['title']
    desc = info['description']
    author = info['author']
    ts = info.get('publish_date', 0)
    date = datetime.fromtimestamp(ts).strftime('%Y-%m-%d') if ts else '?'
    dur = info.get('duration', 0)
    
    gh_links = list(dict.fromkeys(re.findall(r'https?://github\.com/[\w\-./]+', desc)))
    
    # 标签
    tags = []
    tl = title.lower()
    dl = desc.lower()
    if any(kw in tl+dl for kw in ['ppt', 'slide', '幻灯片']): tags.append('PPT')
    if any(kw in tl+dl for kw in ['登录', 'login', '动画', 'animation', 'react', 'html']): tags.append('前端开发')
    if any(kw in tl+dl for kw in ['master', '教程', '使用']): tags.append('教程/指南')
    if not tags: tags.append('工具/效率')
    
    # 一句话
    first_line = [l.strip() for l in desc.split('\n') if l.strip() and not l.startswith('http')]
    one_liner = first_line[0][:100] if first_line else ''
    
    # 转录文本
    txt_path = os.path.join(RAW, bvid, f'{bvid}.txt')
    transcript = ''
    if os.path.exists(txt_path):
        with open(txt_path, 'r', encoding='utf-8') as f:
            transcript = f.read()[:500]
    
    card = f'''---
id: {bvid}
title: "{title}"
author: "{author}"
date: "{date}"
duration_s: {dur}
tags: {json.dumps(tags, ensure_ascii=False)}
source_url: "https://www.bilibili.com/video/{bvid}"
---

# {title[:40]}

**一句话**: {one_liner}

## 核心内容

{transcript if transcript else '(转录中...)'}

## 开源链接

'''
    if gh_links:
        for gl in gh_links:
            card += f'- {gl}\n'
    else:
        card += '- (简介中未发现GitHub链接)\n'
    
    card += f'''
## 原始简介

{desc[:400]}
'''
    
    cp = os.path.join(CARDS, f'{bvid}.md')
    with open(cp, 'w', encoding='utf-8') as f:
        f.write(card)
    print(f'卡片: {bvid} OK')

# 更新index.yaml + 重建HTML
print('\n更新索引...')
subprocess.run([sys.executable, 'D:/hanako/技能掌握/build_index.py'], capture_output=True)
subprocess.run([sys.executable, 'D:/hanako/技能掌握/build_viewer.py'], capture_output=True)
print('索引和HTML已更新')
