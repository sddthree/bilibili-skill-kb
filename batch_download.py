"""
批量处理B站收藏夹视频：下载音频 + 保存信息 + 抓评论
"""
import subprocess
import sys
import os
import urllib.request
import json
import ssl
import time

# === 配置 ===
COOKIE_FILE = "D:/hanako/技能掌握/bilibili_cookies.txt"
RAW_DIR = "D:/hanako/技能掌握/raw"
SKIP_IDS = {"BV1j19oB4E8C"}  # 已完成的视频

# === 获取收藏夹所有BV号 ===
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
H = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com"}

url = "https://api.bilibili.com/x/v3/fav/resource/list?media_id=4075749386&pn=1&ps=25&platform=web"
req = urllib.request.Request(url, headers=H)
data = json.loads(urllib.request.urlopen(req, timeout=15, context=ctx).read())

if data["code"] != 0:
    print(f"获取收藏夹失败: {data['code']}")
    sys.exit(1)

medias = data["data"]["medias"]
all_bvids = [m["bvid"] for m in medias]

# 过滤已完成的
pending = [bv for bv in all_bvids if bv not in SKIP_IDS]
print(f"总共 {len(all_bvids)} 个视频, 已完成 {len(SKIP_IDS)} 个, 待处理 {len(pending)} 个\n")

# === 逐个处理 ===
success = 0
failed = []

for i, bvid in enumerate(pending, 1):
    out_dir = os.path.join(RAW_DIR, bvid)
    os.makedirs(out_dir, exist_ok=True)
    
    mp3_path = os.path.join(out_dir, f"{bvid}.mp3")
    source_path = os.path.join(out_dir, "source.json")
    comments_path = os.path.join(out_dir, "comments.json")
    
    print(f"[{i}/{len(pending)}] {bvid}...", end=" ")
    
    # 1. 下载音频（跳过已有）
    if not os.path.exists(mp3_path):
        try:
            r = subprocess.run([
                sys.executable, "-m", "yt_dlp",
                "--cookies", COOKIE_FILE,
                "--extract-audio", "--audio-format", "mp3", "--audio-quality", "0",
                "-o", f"{out_dir}/{bvid}.%(ext)s",
                "--no-check-certificate",
                "--no-warnings",
                f"https://www.bilibili.com/video/{bvid}"
            ], capture_output=True, text=True, timeout=120)
            if r.returncode != 0:
                print(f"下载失败")
                failed.append((bvid, "download"))
                continue
        except subprocess.TimeoutExpired:
            print(f"下载超时")
            failed.append((bvid, "download_timeout"))
            continue
    else:
        print("(音频已有)", end=" ")
    
    # 2. 保存视频信息
    if not os.path.exists(source_path):
        try:
            info_url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
            req = urllib.request.Request(info_url, headers=H)
            resp = urllib.request.urlopen(req, timeout=10, context=ctx)
            vdata = json.loads(resp.read())
            if vdata["code"] != 0:
                print(f"获取信息失败")
                failed.append((bvid, "info"))
                continue
            v = vdata["data"]
            info = {
                "title": v["title"], "bvid": bvid, "aid": v["aid"],
                "author": v["owner"]["name"], "duration": v["duration"],
                "description": v["desc"], "publish_date": v["pubdate"],
                "tags": v.get("tname", ""),
                "url": f"https://www.bilibili.com/video/{bvid}"
            }
            with open(source_path, "w", encoding="utf-8") as f:
                json.dump(info, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"信息失败: {e}")
            failed.append((bvid, "info"))
            continue
    
    # 3. 保存评论
    if not os.path.exists(comments_path):
        try:
            # 需要aid
            with open(source_path, "r", encoding="utf-8") as f:
                aid = json.load(f)["aid"]
            all_replies = []
            for pn in range(1, 3):
                reply_url = f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&pn={pn}&ps=10"
                req2 = urllib.request.Request(reply_url, headers=H)
                d2 = json.loads(urllib.request.urlopen(req2, timeout=10, context=ctx).read())
                if d2["code"] != 0 or not d2.get("data"):
                    break
                replies = d2["data"].get("replies") or []
                if not replies:
                    break
                for rp in replies:
                    all_replies.append({
                        "user": rp["member"]["uname"],
                        "content": rp["content"]["message"],
                        "likes": rp.get("like", 0),
                        "time": rp.get("ctime", 0)
                    })
            all_replies = all_replies[:20]
            with open(comments_path, "w", encoding="utf-8") as f:
                json.dump(all_replies, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"评论失败: {e}")
            # 评论不是关键，继续
            pass
    
    dur = ""
    with open(source_path, "r", encoding="utf-8") as f:
        dur = json.load(f).get("duration", "?")
    print(f"OK ({dur}s)")
    success += 1
    
    # 短暂延迟，避免请求过快
    time.sleep(0.5)

print(f"\n=== 完成 ===")
print(f"成功: {success}, 失败: {len(failed)}")
if failed:
    for bv, reason in failed:
        print(f"  - {bv}: {reason}")
