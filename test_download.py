"""用青梅提供的cookie尝试下载B站视频音频"""
import subprocess
import sys
import os

# 青梅提供的cookie
cookie_str = "DedeUserID=YOUR_UID;  # 替换为你的B站cookie DedeUserID__ckMd5=58205f12b169fba6; bili_jct=bbb5370e1ba6f548a6a62deb1b2c1e6d; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3ODE3MDY2MjcsImlhdCI6MTc4MTQ0NzM2NywicGx0IjotMX0.2oKM-b_0dJUnq5OjsvORKA4OpghGePL-CH173g20Ajg; bili_ticket_expires=1781706567"

bvid = "BV1j19oB4E8C"
out_dir = f"D:/hanako/技能掌握/raw/{bvid}"
os.makedirs(out_dir, exist_ok=True)

cmd = [
    sys.executable, "-m", "yt_dlp",
    "--add-header", f"Cookie: {cookie_str}",
    "--extract-audio",
    "--audio-format", "mp3",
    "--audio-quality", "0",
    "-o", f"{out_dir}/{bvid}.%(ext)s",
    "--no-check-certificate",
    f"https://www.bilibili.com/video/{bvid}"
]

print("正在下载...")
result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
print(result.stdout)
if result.stderr:
    # 只显示最后500字符的错误
    err = result.stderr.strip()
    if len(err) > 500:
        err = err[-500:]
    if err:
        print("STDERR:", err)
