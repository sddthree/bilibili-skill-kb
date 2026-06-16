---
id: BV1DfEr6UE32
title: "开源免费，本地电脑变成\"公网服务器\"，他人也能访问！"
author: "小宇Boi"
date: "2026-06-11"
duration_s: 290
tags: [部署/服务器, 开源工具, Skill, Cloudflare, 内网穿透]
source_url: "https://www.bilibili.com/video/BV1DfEr6UE32"
---

# Cloudflare Tunnel Skill：本地一键变公网

**一句话**: 开源Skill，将本地电脑通过Cloudflare Tunnel暴露为公网可访问的服务器，无需购买云主机。

## 核心内容

1. **两种部署模式**：临时部署随机分配域名，长期部署需自备域名
2. **Agent友好**：直接将此Skill发给Agent即可自动完成部署配置
3. **零成本公网**：基于Cloudflare Tunnel免费方案

## 开源链接

- https://github.com/xiaoyuboi/cloudflare-tunnel-skill

## 适用场景

- 本地AI服务/Web应用对外演示
- 临时公网测试环境搭建
- 无需购买服务器的轻量级公网部署

## 关键限制

- 流量走Cloudflare，国内访问速度可能受影响
- 临时部署域名随机，不适合长期稳定场景
