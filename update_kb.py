"""更新技能知识库索引"""
import os, re

IDX = "D:/hanako/技能掌握/index.yaml"

with open(IDX, "r", encoding="utf-8") as f:
    content = f.read()

# 更新总数
content = content.replace("total_videos: 23", "total_videos: 25")

# 追加两个新技能卡片
new_entries = """
  - id: SKILL-md2video
    title: "md2video · 文稿一键变视频"
    author: "Hanako"
    one_liner: "为Agent设计的六阶段流水线，将任意文稿转化为带中文解说的幻灯片视频，并自动发布到B站"
    github_links:
      - https://github.com/isomoes-video/md2video
    card_file: "cards/SKILL-md2video.md"
    status: completed
  - id: SKILL-guizang-ppt
    title: "歸藏PPT Skill · 瑞士国际主义风幻灯片"
    author: "Hanako"
    one_liner: "开源PPT生成Skill，两套设计系统+5套主题色+22种布局，支持AI配图"
    github_links:
      - https://github.com/op7418/guizang-ppt-skill
    card_file: "cards/SKILL-guizang-ppt.md"
    status: completed
"""

content += new_entries

with open(IDX, "w", encoding="utf-8") as f:
    f.write(content)

print(f"index.yaml updated: 25 cards")

# 重新生成HTML viewer
import subprocess
r = subprocess.run(["python", "D:/hanako/技能掌握/build_viewer.py"], capture_output=True, text=True)
print(r.stdout.strip() or "viewer rebuilt")
