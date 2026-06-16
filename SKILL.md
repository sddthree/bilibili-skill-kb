# B站收藏夹 → 技能知识库

> 从B站「技能包」收藏分区采集视频，自动整理为可检索、可调用的技能卡片。

---

## 背景

青梅在B站收藏了大量知识分享类视频（开源工具、方法技巧等），但平时没时间一一研究。这个技能的目标是：

1. **采集**：登录B站，下载收藏夹视频的音频、简介、热门评论
2. **整理**：将采集素材自动提炼为结构化技能卡片
3. **检索**：后续需要某个技能时，直接检索卡片并执行

---

## 参数配置

| 参数 | 值 |
|------|-----|
| 收藏分区 | **技能包** |
| 视频数量 | **23** 个 |
| 评论区范围 | 热度排序，取 **前20条** |
| 浏览器 | **Edge**（读取已登录的B站 cookie） |
| 整理方式 | **AI自动生成**技能卡片 |
| 工作目录 | `D:/hanako/技能掌握/` |

---

## 目录结构

```
技能掌握/
├── SKILL.md                  ← 本文件（方案 & 执行指引）
├── index.yaml                ← 总索引（检索入口）
├── raw/                      ← 采集原始素材
│   └── {BV号}/
│       ├── source.yaml       ← 标题、简介、链接、发布时间、UP主
│       ├── transcript.md     ← 音频转录文本
│       └── comments.yaml     ← 前20条热门评论
└── cards/                    ← 整理后的技能卡片
    └── {技能标签}.md         ← 可检索的结构化卡片
```

---

## 执行流程

### Phase 1：端到端跑通（1个视频验证）

**目标**：选收藏夹里第1个视频做全流程验证。

#### 1.1 准备工作

```bash
# 安装 yt-dlp（如果未安装）
pip install yt-dlp

# 安装 Whisper（用于音频转文字）
pip install openai-whisper
```

#### 1.2 获取收藏夹视频列表

```bash
# 使用Edge的cookie，获取「技能包」收藏夹的视频列表
yt-dlp \
  --cookies-from-browser edge \
  --flat-playlist \
  --print "%(title)s | %(id)s | %(webpage_url)s" \
  "https://space.bilibili.com/{青me的UID}/favlist?fid={收藏夹ID}"
```

> ⚠️ 首次执行前需要确认两个信息：
> - B站 **UID**（在个人空间URL里）
> - 「技能包」收藏夹的 **fid**（收藏夹URL里的数字）

#### 1.3 下载音频 & 提取信息（单视频测试）

```bash
# 仅下载音频，保存到 raw/{BV号}/ 目录
yt-dlp \
  --cookies-from-browser edge \
  --extract-audio \
  --audio-format mp3 \
  --audio-quality 0 \
  --write-info-json \
  --write-description \
  --output "raw/%(id)s/%(id)s.%(ext)s" \
  "https://www.bilibili.com/video/{BV号}"
```

#### 1.4 音频转文字

```bash
whisper "raw/{BV号}/{BV号}.mp3" \
  --language Chinese \
  --model medium \
  --output_dir "raw/{BV号}/" \
  --output_format txt
```

#### 1.5 抓取评论区（前20条热度排序）

使用B站API获取评论区：

```bash
# B站评论区API（需要视频的oid，从info.json里获取）
# GET https://api.bilibili.com/x/v2/medialist/resource/list?type=1&biz_id={收藏夹ID}&ps=20
```

> 评论抓取有两种方式：
> - **方式A**：通过B站官方API（`api.bilibili.com/x/v2/reply`），需要视频的 aid/oid
> - **方式B**：用浏览器自动化抓取（浏览器已登录，绕过API限制）
>
> Phase 1 先验证方式A，若有限制则切方式B。

#### 1.6 生成技能卡片（AI）

读取 `raw/{BV号}/` 下的所有素材，由AI提炼为结构化卡片，写入 `cards/` 目录。

---

### Phase 2：批量采集 & 整理（全部23个视频）

将Phase 1验证通过的流程自动化，逐步处理收藏夹内全部23个视频：

1. 遍历收藏夹列表
2. 跳过已处理过的（根据 `raw/` 目录判断）
3. 逐视频执行：下载 → 转录 → 抓评论 → 生成卡片
4. 每完成一个即更新 `index.yaml`
5. 支持断点续传（中断后重跑只处理未完成的）

---

### Phase 3：接入检索 & 调用

完成整理后，这个知识库将成为可用的技能调度系统。

**index.yaml 结构**（检索入口，GitHub链接直接放在索引层）：

```yaml
cards:
  - id: BV号
    title: "视频标题"
    author: "UP主"
    tags: [标签1, 标签2]
    one_liner: "一句话描述"
    github_links:        # ⭐ 从简介提取的GitHub链接（检索核心）
      - https://github.com/xxx
    other_links:          # 其他相关链接（项目主页、文档等）
      - https://xxx
    card_file: "cards/xxx.md"
    status: completed
```

检索策略：
- 青梅提出需求时，先查 index.yaml 的关键字段（tags + one_liner + github_links）
- 找到匹配后将对应的 card_file 加载为完整上下文
- 如果是可安装工具，直接下载配置
- 如果是方法论，提取关键步骤呈现

---

## 技能卡片模板

每张卡片遵循以下结构，确保可检索、可执行：

```markdown
---
id: {BV号}
title: "{视频标题}"
author: "{UP主名称}"
date: "{发布日期}"
tags: [分类标签1, 分类标签2, 分类标签3]
score: 5
---

# {技能名称}

**一句话**: {一句话说清楚这个技能/工具解决什么问题}

## 来源

- B站: [{视频标题}](https://www.bilibili.com/video/{BV号})
- 发布时间: {日期}

## 核心内容

{从转录文本中提炼的3~5个关键要点}

## 开源链接

{从简介中提取的GitHub/文档链接}

## 使用方式

```bash
# 安装 & 运行的核心命令
```

## 适用场景

{什么情况下用这个技能}

## 关联技能

{与本技能协同使用的其他技能卡片}
```

---

## 依赖清单

| 工具 | 用途 | 安装方式 |
|------|------|----------|
| `yt-dlp` | 下载B站视频音频、提取元数据 | `pip install yt-dlp` |
| `openai-whisper` | 音频转文字 | `pip install openai-whisper` |
| Edge浏览器 | 读取已登录的B站cookie | 系统自带 |
| `pyyaml` | 读写 index.yaml | `pip install pyyaml` |

---

## 注意事项

1. **Cookie时效**：yt-dlp从Edge读取的cookie有有效期，如果提示登录过期，需在Edge里重新登录B站
2. **Whisper性能**：`medium` 模型单视频约需3~8分钟（取决于视频长度和硬件）。23个视频预计转录时间：1~3小时
3. **磁盘空间**：23个视频的音频文件约需 500MB~2GB 存储
4. **隐私性**：所有数据仅存储在本地 `D:/hanako/技能掌握/` 下，不上传任何云端

---

## 当前状态

| 阶段 | 状态 | 说明 |
|------|------|------|
| Phase 1 | ✅ 已完成 | BV1j19oB4E8C 端到端跑通（下载→转录→卡片） |
| Phase 2 | ✅ 基本完成 | 22个视频音频+信息+评论已采集，23张卡片已生成（部分待转录补充） |
| Phase 3 | ⬜ 待开始 | 卡片积累到一定数量后接入 |
