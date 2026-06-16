"""下载2个新视频的音频+信息+评论"""
import subprocess, sys, os, json, urllib.request, ssl, time

COOKIE = 'D:/hanako/技能掌握/bilibili_cookies.txt'
RAW = 'D:/hanako/技能掌握/raw'
H = {'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.bilibili.com'}
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

new_bvids = ['BV1uc9WBEEww', 'BV1HnEc6WEuX']

for bvid in new_bvids:
    od = os.path.join(RAW, bvid)
    os.makedirs(od, exist_ok=True)
    print(f'[{bvid}]')
    
    # 下载音频
    mp3 = os.path.join(od, f'{bvid}.mp3')
    if not os.path.exists(mp3):
        r = subprocess.run([sys.executable, '-m', 'yt_dlp', '--cookies', COOKIE,
            '--extract-audio', '--audio-format', 'mp3', '--audio-quality', '0',
            '-o', f'{od}/{bvid}.%(ext)s', '--no-check-certificate', '--no-warnings',
            f'https://www.bilibili.com/video/{bvid}'],
            capture_output=True, text=True, timeout=120)
        ok = os.path.exists(mp3)
        sz = os.path.getsize(mp3) if ok else 0
        print(f'  音频: {"OK" if ok else "FAIL"} {sz} bytes')
    else:
        print(f'  音频: (已存在)')
    
    # 视频信息
    info_url = f'https://api.bilibili.com/x/web-interface/view?bvid={bvid}'
    req = urllib.request.Request(info_url, headers=H)
    vd = json.loads(urllib.request.urlopen(req, timeout=10, context=ctx).read())
    v = vd['data']
    info = {
        'title': v['title'], 'bvid': bvid, 'aid': v['aid'],
        'author': v['owner']['name'], 'duration': v['duration'],
        'description': v['desc'], 'publish_date': v['pubdate'],
        'url': f'https://www.bilibili.com/video/{bvid}'
    }
    with open(f'{od}/source.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, ensure_ascii=False, indent=2)
    with open(f'{od}/description.txt', 'w', encoding='utf-8') as f:
        f.write(v['desc'])
    print(f'  信息: OK {v["title"][:40]}')
    
    # 评论
    cp = os.path.join(od, 'comments.json')
    if not os.path.exists(cp):
        all_r = []
        for pn in range(1, 3):
            rurl = f'https://api.bilibili.com/x/v2/reply?type=1&oid={v["aid"]}&sort=2&pn={pn}&ps=10'
            req2 = urllib.request.Request(rurl, headers=H)
            d2 = json.loads(urllib.request.urlopen(req2, timeout=10, context=ctx).read())
            if d2['code'] != 0 or not d2.get('data'):
                break
            replies = d2['data'].get('replies') or []
            if not replies:
                break
            for rp in replies:
                all_r.append({
                    'user': rp['member']['uname'],
                    'content': rp['content']['message'],
                    'likes': rp.get('like', 0)
                })
        with open(cp, 'w', encoding='utf-8') as f:
            json.dump(all_r[:20], f, ensure_ascii=False, indent=2)
        print(f'  评论: OK {len(all_r[:20])}条')
    
    time.sleep(0.5)
    print()

print('Done')
