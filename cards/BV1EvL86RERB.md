---
id: BV1EvL86RERB
title: "AI用代码写了一首歌，导入FL Studio居然真能听(已开源)"
author: "增殖的指名者"
date: "2026-05-21"
duration_s: 247
tags: [AI音乐, MIDI生成, 开源工具, 程序化编曲, LLM应用]
source_url: "https://www.bilibili.com/video/BV1EvL86RERB"
---

# Midra：AI作曲Agent（自然语言→MIDI）

**一句话**: 开源AI作曲Agent，用自然语言描述音乐情绪，LLM生成结构化MIDI文件，可导入FL Studio等DAW继续编辑。

## 核心内容

1. **自然语言→MIDI**：输入"孤独夜晚小调，深沉贝斯与氛围弦乐"，AI输出可编辑的MIDI文件
2. **结构化编曲**：将音乐拆解为和弦进行、旋律走向、节奏型、乐器分工、段落结构等可参数化模块
3. **LLM驱动**：利用LLM从海量文本中学到的多模态音乐知识，不直接生成音频而是生成MIDI结构
4. **保留创作空间**：MIDI格式确保生成后可在DAW中继续编辑调整

## 开源链接

- https://github.com/XIAODUOLU/Midra

## 适用场景

- AI辅助音乐创作和灵感获取
- 程序化编曲实验
- 游戏/视频配乐快速原型
- 非音乐人通过文字描述生成音乐素材

## 关键限制

- MIDI音质取决于音源库
- LLM对音乐的理解基于文本描述，不保证音乐理论的严谨性
