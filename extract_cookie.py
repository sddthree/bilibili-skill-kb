"""从Edge浏览器提取B站cookie，用于yt-dlp下载"""
import json
import os
import subprocess
import sys

try:
    import browser_cookie3
except ImportError:
    print("请先安装: pip install browser-cookie3")
    sys.exit(1)

# 从Edge提取bilibili的cookie
try:
    cj = browser_cookie3.edge(domain_name="bilibili.com")
except Exception as e:
    print(f"Edge cookie读取失败: {e}")
    print("\n可能原因:")
    print("1. Edge浏览器正在运行中，锁定了cookie数据库")
    print("2. 需要在Edge中先登录B站")
    print("\n请尝试: 关闭所有Edge窗口后重新运行此脚本")
    sys.exit(1)

# 转换为Netscape格式（yt-dlp可用）
cookies = []
for cookie in cj:
    if "bilibili" in cookie.domain:
        # Netscape cookie格式: domain flag path secure expiration name value
        secure = "TRUE" if cookie.secure else "FALSE"
        expires = str(int(cookie.expires)) if cookie.expires else "0"
        cookies.append(
            f"{cookie.domain}\t{secure}\t{cookie.path}\t"
            f"{secure}\t{expires}\t{cookie.name}\t{cookie.value}"
        )

if not cookies:
    print("未找到B站相关cookie。请确认是否在Edge中登录了B站。")
    sys.exit(1)

# 保存为Netscape格式cookie文件
cookie_file = "D:/hanako/技能掌握/bilibili_cookies.txt"
with open(cookie_file, "w", encoding="utf-8") as f:
    f.write("# Netscape HTTP Cookie File\n")
    f.write("# Extracted from Edge\n\n")
    f.write("\n".join(cookies))

print(f"成功提取 {len(cookies)} 个B站cookie → {cookie_file}")

# 测试下载
bvid = "BV1j19oB4E8C"
out_dir = f"D:/hanako/技能掌握/raw/{bvid}"
os.makedirs(out_dir, exist_ok=True)

cmd = [
    sys.executable, "-m", "yt_dlp",
    "--cookies", cookie_file,
    "--extract-audio",
    "--audio-format", "mp3",
    "--audio-quality", "0",
    "-o", f"{out_dir}/{bvid}.%(ext)s",
    f"https://www.bilibili.com/video/{bvid}"
]

print(f"\n开始下载...")
result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
print(result.stdout)
if result.stderr:
    print("STDERR:", result.stderr[-500:])
