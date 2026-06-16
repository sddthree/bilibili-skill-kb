"""保存评论到文件"""
import urllib.request, json, ssl, os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
H = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com"}

bvid = "BV1j19oB4E8C"
out_dir = f"D:/hanako/技能掌握/raw/{bvid}"

# 获取视频信息
url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
req = urllib.request.Request(url, headers=H)
data = json.loads(urllib.request.urlopen(req, timeout=10, context=ctx).read())
v = data["data"]
aid = v["aid"]

# 保存视频信息
info = {
    "title": v["title"],
    "bvid": bvid,
    "aid": aid,
    "author": v["owner"]["name"],
    "duration": v["duration"],
    "description": v["desc"],
    "publish_date": v["pubdate"],
    "tags": v.get("tname", ""),
    "url": f"https://www.bilibili.com/video/{bvid}"
}

with open(f"{out_dir}/source.json", "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=2)

print(f"视频信息已保存: {info['title']}")

# 保存简介
with open(f"{out_dir}/description.txt", "w", encoding="utf-8") as f:
    f.write(v["desc"])
print(f"简介已保存 ({len(v['desc'])} 字)")

# 获取评论（热度排序，前20条）
all_replies = []
for pn in range(1, 3):  # 每页最多10条，取2页 = 20条
    reply_url = f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&pn={pn}&ps=10"
    req2 = urllib.request.Request(reply_url, headers=H)
    data2 = json.loads(urllib.request.urlopen(req2, timeout=10, context=ctx).read())
    if data2["code"] != 0 or not data2.get("data"):
        break
    replies = data2["data"].get("replies") or []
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
with open(f"{out_dir}/comments.json", "w", encoding="utf-8") as f:
    json.dump(all_replies, f, ensure_ascii=False, indent=2)

print(f"评论已保存: {len(all_replies)} 条")
