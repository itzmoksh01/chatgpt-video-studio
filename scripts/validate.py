import sys
from pathlib import Path
import subprocess

folder = Path(sys.argv[1] if len(sys.argv) > 1 else "output")
videos = list(folder.glob("*.mp4"))
if not videos:
    print("No MP4 output found (render may have failed).")
    sys.exit(1)
for video in videos:
    if video.stat().st_size < 1024:
        raise SystemExit(f"Output too small: {video}")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(video)],
        capture_output=True, text=True
    )
    if probe.returncode != 0:
        raise SystemExit(f"ffprobe failed for {video}: {probe.stderr}")
    print(f"VALID: {video.name} | duration={probe.stdout.strip()}s | {video.stat().st_size} bytes")
