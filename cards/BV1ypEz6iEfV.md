---
id: BV1ypEz6iEfV
title: "开源第 3 天：我把 README、许可证和 demo 项目补齐了"
author: "AitalkCloud"
date: "2026-06-10"
duration_s: 87
tags: [音频/TTS, 开源项目, 架构设计, Provider模式]
source_url: "https://www.bilibili.com/video/BV1ypEz6iEfV"
---

# TTS Provider解耦设计

**一句话**: 开源项目的TTS模块解耦实践——定义统一TTSProvider协议，支持多种本地语音引擎自由切换。

## 核心内容

1. **统一TTS接口**：定义`TTSProvider`协议，任何本地语音服务只需实现协议即可接入
2. **默认离线**：未配置TTS时功能不受影响（仍可编辑和估算时长），默认不联网
3. **支持的Provider类型**：
   - `manual`：默认Provider，不偷偷联网
   - `local-http`：接本地或自托管TTS服务（GPT-SoVITS / Fish Speech / Piper / ChatTTS等）
4. **架构原则**：开源版默认安静——不联网、不绑定特定云厂商、不需要私有后端账号

## 开源链接

- （视频标题为"开源第3天"，具体GitHub地址待转录后补充。推测搜索：AitalkCloud相关仓库）

## 适用场景

- 本地TTS方案选型参考
- Provider/Adapter架构模式的学习案例
- 与Hana的TTS模块设计对比
