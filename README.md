# 技能知识库 · B站收藏夹自动化

> 从B站收藏夹到可用知识：一条自动化管道。采集 → 整理 → 检索 → 调度。

## 这是什么

在B站收藏了大量知识分享类视频（开源工具、方法技巧），但没时间逐一研究？这个项目帮你：

1. **采集**：自动下载收藏夹视频的音频、简介、热门评论，提取GitHub开源链接
2. **整理**：AI自动将原始素材提炼为结构化技能卡片
3. **检索**：按关键词检索卡片，找到技能后直接执行安装

## 快速开始

```bash
# 1. 安装依赖
pip install yt-dlp openai-whisper pyyaml

# 2. 获取收藏夹列表
python fetch_fav.py

# 3. 批量下载+整理
python batch_download.py
python build_index.py

# 4. 可视化浏览
# 在浏览器打开 技能知识库.html
```

## 目录结构

```
├── SKILL.md              # 方案文档
├── index.yaml            # 总索引（含所有GitHub链接）
├── 技能知识库.html        # 可视化卡片浏览界面
├── raw/                  # 原始素材
│   └── {BV号}/
│       ├── {BV号}.mp3    # 音频
│       ├── {BV号}.txt    # 转录文本
│       ├── source.json   # 视频信息
│       └── comments.json # 热门评论
├── cards/                # 结构化技能卡片
│   └── {技能}.md
├── fetch_fav.py          # 获取收藏夹
├── batch_download.py     # 批量下载+信息采集
├── build_index.py        # 生成索引
├── build_viewer.py       # 生成可视化HTML
└── gen_cards.py          # 批量生成卡片
```

## 技术栈

| 工具 | 用途 |
|------|------|
| yt-dlp | B站视频音频下载 |
| openai-whisper | 中文语音转录 |
| B站公开API | 视频信息+评论区 |
| Pillow + YAML | 索引管理 |

## 配置

- **收藏夹**：修改 `fetch_fav.py` 中的 `MEDIA_ID` 为你的收藏夹ID
- **Cookie**：B站登录后，从Edge浏览器提取cookie用于下载音频
- **API Key**：如需TTS配音，配置DashScope API Key

## License

MIT
