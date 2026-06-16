import urllib.request, json, ssl
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
H = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com"}

# 测试评论API第二页
url = "https://api.bilibili.com/x/v2/reply?type=1&oid=116509460401271&sort=2&pn=2&ps=10"
req = urllib.request.Request(url, headers=H)
d = json.loads(urllib.request.urlopen(req, timeout=10, context=ctx).read())
print("code:", d.get("code"))
print("data:", type(d.get("data")))
if d.get("data"):
    print("keys:", list(d["data"].keys()))
    replies = d["data"].get("replies")
    if replies:
        print("replies count:", len(replies))
    else:
        print("replies is None")
