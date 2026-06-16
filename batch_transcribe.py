"""批量Whisper转录 - tiny模型，快速模式"""
import subprocess
import sys
import os
import time

RAW_DIR = "D:/hanako/技能掌握/raw"
SKIP_IDS = {"BV1j19oB4E8C"}  # 已完成转录

# 找到所有已有mp3但未转录的目录
pending = []
for d in os.listdir(RAW_DIR):
    if d in SKIP_IDS:
        continue
    dir_path = os.path.join(RAW_DIR, d)
    mp3 = os.path.join(dir_path, f"{d}.mp3")
    txt = os.path.join(dir_path, f"{d}.txt")
    if os.path.exists(mp3) and not os.path.exists(txt):
        pending.append(d)

print(f"待转录: {len(pending)} 个视频")
total_start = time.time()

for i, bvid in enumerate(pending, 1):
    mp3_path = os.path.join(RAW_DIR, bvid, f"{bvid}.mp3")
    out_dir = os.path.join(RAW_DIR, bvid)
    
    # 检查文件大小（跳过空文件）
    size_mb = os.path.getsize(mp3_path) / (1024 * 1024)
    print(f"[{i}/{len(pending)}] {bvid} ({size_mb:.1f}MB)...", end=" ", flush=True)
    
    start = time.time()
    try:
        r = subprocess.run([
            sys.executable, "-m", "whisper",
            mp3_path,
            "--language", "Chinese",
            "--model", "tiny",
            "--output_dir", out_dir,
            "--output_format", "txt",
            "--no_speech_threshold", "0.6",
            "--logprob_threshold", "-1.0"
        ], capture_output=True, text=True, timeout=600)
        
        elapsed = time.time() - start
        if os.path.exists(os.path.join(out_dir, f"{bvid}.txt")):
            print(f"OK ({elapsed:.0f}s)")
        else:
            print(f"转录失败 ({elapsed:.0f}s)")
            # 检查错误
            stderr = r.stderr.strip()
            if stderr:
                print(f"  ERR: {stderr[-200:]}")
    except subprocess.TimeoutExpired:
        print(f"超时")
    except Exception as e:
        print(f"异常: {e}")

total_elapsed = time.time() - total_start
print(f"\n全部完成! 耗时 {total_elapsed/60:.1f} 分钟")
