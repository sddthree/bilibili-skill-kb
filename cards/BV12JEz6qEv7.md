---
id: BV12JEz6qEv7
title: "md2video v0.1.5 自我介绍：把一份文稿变成会说话的视频"
author: "isomoes"
date: "2026-06-10"
duration_s: 220
tags: [视频生成, AI Agent, Skill, 自动化, 内容创作, B站]
source_url: "https://www.bilibili.com/video/BV12JEz6qEv7"
---

# md2video：文稿一键变视频

**一句话**: 为Agent设计的Markdown→视频工作流，六步流水线将文稿变成带中文解说的幻灯片视频，并自动发布到B站。

## 核心内容

1. **六步流水线**：生成幻灯片+解说稿 → 逐页配音 → 合成视频（主链路） → 可选生成简介/封面 → 发布到B站
2. **Agent友好**：每个阶段一个prompt，人工审核后再进入下一步，所有产物收在同一工作区目录
3. **B站一键发布**（v0.1.5新特性）：上传脚本直接读取本地浏览器cookie，标题简介取自intro.txt、封面取自thumbnail.png，发布前先dry-run预览
4. **仓库结构清晰**：`prompts/`（Agent阶段指令）+ `scripts/`（可独立运行的Python工具）

## 开源链接

- https://github.com/isomoes-video/md2video

## 使用方式

```bash
# 克隆仓库后，配置Agent即可使用
# 输入：Markdown文稿
# 输出：带中文解说的幻灯片视频
```

## 适用场景

- 技术博客转视频教程
- 知识分享内容批量视频化
- Agent自动化内容生产流水线
- 与Hana技能系统集成，实现文稿→视频全自动

## 关键限制

- 配音质量取决于TTS引擎
- B站上传需读取本地浏览器cookie（与本次采集遇到的cookie问题类似）
