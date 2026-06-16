"""
B站收藏夹内容获取脚本
不需要登录，使用公开API获取收藏夹视频列表信息
"""
import urllib.request
import json
import ssl

# 绕过SSL验证（防止某些网络环境的问题）
ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

def fetch_fav_list(media_id, page=1, page_size=25):
    url = f"https://api.bilibili.com/x/v3/fav/resource/list?media_id={media_id}&pn={page}&ps={page_size}&platform=web"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": "https://www.bilibili.com"
    }
    req = urllib.request.Request(url, headers=headers)
    resp = urllib.request.urlopen(req, timeout=15, context=ssl_ctx)
    return json.loads(resp.read())


if __name__ == "__main__":
    MEDIA_ID = "4075749386"  # 技能包收藏夹

    data = fetch_fav_list(MEDIA_ID, page=1, page_size=25)

    if data.get("code") == 0:
        medias = data["data"]["medias"]
        info = data["data"].get("info", {})
        print(f"收藏夹: {info.get('title', '(公开收藏夹)')}")
        print(f"共 {len(medias)} 个视频:\n")

        for i, m in enumerate(medias, 1):
            title = m["title"]
            bvid = m["bvid"]
            duration = m.get("duration", "?")
            author = m["upper"]["name"]
            intro = m.get("intro", "")[:60]
            print(f"{i:02d}. [{bvid}] {title}")
            print(f"    UP: {author} | 时长: {duration}s | 简介: {intro}...")
            print()
    else:
        print(f"API返回错误: code={data['code']}, msg={data.get('message', '')}")
