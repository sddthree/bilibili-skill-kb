"""批量生成技能卡片基础框架"""
import json
import os
import re
from datetime import datetime

RAW_DIR = "D:/hanako/技能掌握/raw"
CARDS_DIR = "D:/hanako/技能掌握/cards"
SKIP = {"BV1j19oB4E8C"}  # 已完成的

generated = 0
for d in sorted(os.listdir(RAW_DIR)):
    if d in SKIP:
        continue
    
    source_path = os.path.join(RAW_DIR, d, "source.json")
    if not os.path.exists(source_path):
        continue
    
    with open(source_path, "r", encoding="utf-8") as f:
        info = json.load(f)
    
    title = info["title"]
    author = info.get("author", "?")
    desc = info.get("description", "")
    bvid = info["bvid"]
    ts = info.get("publish_date", 0)
    date = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "?"
    duration = info.get("duration", 0)
    
    # 提取链接
    github_links = list(dict.fromkeys(re.findall(r'https?://github\.com/[\w\-./]+', desc)))
    all_urls = re.findall(r'https?://[^\s<>"]+', desc)
    other_links = [u for u in all_urls if u not in github_links and "bilibili" not in u][:5]
    
    # 标签推测
    tags = []
    title_lower = title.lower()
    desc_lower = desc.lower()
    if any(kw in title_lower + desc_lower for kw in ["agent", "智能体", "ai"]): tags.append("AI Agent")
    if any(kw in title_lower + desc_lower for kw in ["开源", "github", "open source"]): tags.append("开源工具")
    if any(kw in title_lower + desc_lower for kw in ["视频", "剪辑", "编辑", "video"]): tags.append("视频处理")
    if any(kw in title_lower + desc_lower for kw in ["知识库", "knowledge", "rag", "知识图谱"]): tags.append("知识管理")
    if any(kw in title_lower + desc_lower for kw in ["skill", "技能"]): tags.append("Skill")
    if any(kw in title_lower + desc_lower for kw in ["ppt", "slide", "演示"]): tags.append("PPT")
    if any(kw in title_lower + desc_lower for kw in ["桌面", "桌宠", "desktop", "伴侣"]): tags.append("桌面工具")
    if any(kw in title_lower + desc_lower for kw in ["模型", "建模", "3d", "2d", "live2d"]): tags.append("模型/建模")
    if any(kw in title_lower + desc_lower for kw in ["mcp", "电脑", "控制", "automation"]): tags.append("自动化/MCP")
    if any(kw in title_lower + desc_lower for kw in ["tts", "语音", "声音", "音频"]): tags.append("音频/TTS")
    if any(kw in title_lower + desc_lower for kw in ["服务器", "server", "部署", "cloudflare", "tunnel"]): tags.append("部署/服务器")
    if any(kw in title_lower + desc_lower for kw in ["小说", "故事", "阅读", "互动"]): tags.append("内容创作")
    if any(kw in title_lower + desc_lower for kw in ["音乐", "歌", "midi", "fl studio"]): tags.append("音乐/音频")
    if any(kw in title_lower + desc_lower for kw in ["多平台", "上传", "发布"]): tags.append("多平台发布")
    if not tags:
        tags.append("工具/效率")
    
    # 生成一句话描述（从简介第一句提取）
    one_liner = ""
    if desc:
        first_line = desc.split("\n")[0].strip()[:120]
        one_liner = first_line
    
    # 写卡片文件
    safe_name = re.sub(r'[\\/*?:"<>|]', '', title)[:50]
    card_path = os.path.join(CARDS_DIR, f"{bvid}.md")
    
    card = f"""---
id: {bvid}
title: "{title}"
author: "{author}"
date: "{date}"
duration_s: {duration}
tags: {json.dumps(tags, ensure_ascii=False)}
source_url: "https://www.bilibili.com/video/{bvid}"
---

# {safe_name}

**一句话**: {one_liner}

## 核心内容

（待转录完成后补充）

## 开源链接

"""
    if github_links:
        for gl in github_links:
            card += f"- {gl}\n"
    else:
        card += "- （简介中未发现GitHub链接）\n"
    
    if other_links:
        card += "\n## 其他链接\n\n"
        for ol in other_links[:3]:
            card += f"- {ol}\n"
    
    card += f"""
## 原始简介

{desc[:500]}
"""
    
    with open(card_path, "w", encoding="utf-8") as f:
        f.write(card)
    
    print(f"✅ [{bvid}] {title[:40]}")
    generated += 1

print(f"\n共生成 {generated} 张卡片")
