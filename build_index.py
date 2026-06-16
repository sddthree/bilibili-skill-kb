"""扫描所有source.json，提取GitHub链接，生成index.yaml"""
import json
import os
import re
from datetime import datetime

RAW_DIR = "D:/hanako/技能掌握/raw"

cards = []

for d in sorted(os.listdir(RAW_DIR)):
    source_path = os.path.join(RAW_DIR, d, "source.json")
    if not os.path.exists(source_path):
        continue
    
    with open(source_path, "r", encoding="utf-8") as f:
        info = json.load(f)
    
    # 提取GitHub链接
    desc = info.get("description", "")
    github_links = re.findall(r'https?://github\.com/[\w\-./]+', desc)
    # 去重
    github_links = list(dict.fromkeys(github_links))
    
    # 其他链接
    all_urls = re.findall(r'https?://[^\s<>"]+', desc)
    other_links = [u for u in all_urls if u not in github_links and "bilibili" not in u]
    other_links = list(dict.fromkeys(other_links))[:5]  # 最多5个
    
    # 日期
    ts = info.get("publish_date", 0)
    date_str = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "?"
    
    # 标签（从标题和简介推测）
    title = info.get("title", "")
    tags = []
    
    card = {
        "id": info["bvid"],
        "title": title,
        "author": info.get("author", "?"),
        "date": date_str,
        "duration_s": info.get("duration", 0),
        "tags": tags,
        "one_liner": "",
        "github_links": github_links,
        "other_links": other_links,
        "card_file": f"cards/{d}.md",
        "status": "pending"
    }
    cards.append(card)
    print(f"[{card['id']}] {title[:50]}...")
    if github_links:
        for gl in github_links:
            print(f"  ⭐ GitHub: {gl}")
    if other_links:
        for ol in other_links[:3]:
            print(f"  🔗 {ol}")
    print()

# 生成index.yaml
index = {
    "collection": "技能包",
    "total_videos": len(cards),
    "last_updated": datetime.now().strftime("%Y-%m-%d"),
    "cards": cards
}

with open("D:/hanako/技能掌握/index.yaml", "w", encoding="utf-8") as f:
    f.write("# B站技能知识库 - 总索引\n")
    f.write("# 自动生成，每次采集完成后更新\n\n")
    # 手动写入YAML格式（简单方式）
    f.write(f"collection: 技能包\n")
    f.write(f"total_videos: {len(cards)}\n")
    f.write(f"last_updated: \"{datetime.now().strftime('%Y-%m-%d')}\"\n\n")
    f.write("cards:\n")
    for c in cards:
        f.write(f"  - id: {c['id']}\n")
        f.write(f"    title: \"{c['title']}\"\n")
        f.write(f"    author: \"{c['author']}\"\n")
        f.write(f"    date: \"{c['date']}\"\n")
        f.write(f"    duration_s: {c['duration_s']}\n")
        f.write(f"    one_liner: \"\"\n")
        if c['github_links']:
            f.write(f"    github_links:\n")
            for gl in c['github_links']:
                f.write(f"      - {gl}\n")
        else:
            f.write(f"    github_links: []\n")
        if c['other_links']:
            f.write(f"    other_links:\n")
            for ol in c['other_links']:
                f.write(f"      - {ol}\n")
        else:
            f.write(f"    other_links: []\n")
        f.write(f"    card_file: \"{c['card_file']}\"\n")
        f.write(f"    status: pending\n")

print(f"\n=== index.yaml 已生成 ===")
print(f"共 {len(cards)} 个视频")
gh_count = sum(1 for c in cards if c['github_links'])
print(f"含GitHub链接: {gh_count} 个")
