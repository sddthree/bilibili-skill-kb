"""测试B站评论API是否需要登录"""
import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://www.bilibili.com"
}

bvid = "BV1j19oB4E8C"

# 1. 获取视频aid
url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
req = urllib.request.Request(url, headers=headers)
resp = urllib.request.urlopen(req, timeout=10, context=ctx)
data = json.loads(resp.read())

if data["code"] != 0:
    print(f"获取视频信息失败: code={data['code']}")
    exit(1)

aid = data["data"]["aid"]
title = data["data"]["title"]
print(f"视频: {title} (aid={aid})")

# 2. 获取评论 (sort=2 按热度)
reply_url = f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&pn=1&ps=5"
req2 = urllib.request.Request(reply_url, headers=headers)
resp2 = urllib.request.urlopen(req2, timeout=10, context=ctx)
data2 = json.loads(resp2.read())

if data2["code"] == 0:
    page = data2["data"]["page"]
    replies = data2["data"]["replies"]
    print(f"评论区: 共 {page['count']} 条评论, 获取到 {len(replies)} 条")
    print()
    for i, rp in enumerate(replies, 1):
        uname = rp["member"]["uname"]
        content = rp["content"]["message"]
        likes = rp.get("like", 0)
        print(f"{i}. [{likes}赞] {uname}: {content[:100]}")
else:
    print(f"评论API失败: code={data2['code']}, msg={data2.get('message', '')}")
