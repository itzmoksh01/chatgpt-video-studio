import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run(cmd, cwd=None, env=None):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.run(list(map(str, cmd)), cwd=cwd, env=env, check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--engine", default="auto")
    ap.add_argument("--quality", choices=["preview", "final"], default="preview")
    ap.add_argument("--output-dir", default="output")
    args = ap.parse_args()

    job_path = (ROOT / args.project).resolve()
    if not job_path.is_file() or ROOT not in job_path.parents:
        raise SystemExit(f"Job file not found or outside repository: {job_path}")
    job = json.loads(job_path.read_text(encoding="utf-8"))
    engine = job.get("engine", "ffmpeg") if args.engine == "auto" else args.engine
    if engine not in {"ffmpeg", "blender", "manim", "remotion"}:
        raise SystemExit(f"Unsupported engine: {engine}")

    out_dir = (ROOT / args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    output = out_dir / f"{job_path.stem}-{engine}.mp4"

    if args.quality == "preview":
        scale = min(1.0, 720 / int(job.get("width", 1080)), 1280 / int(job.get("height", 1920)))
        job["width"] = max(2, int(int(job.get("width", 1080)) * scale) // 2 * 2)
        job["height"] = max(2, int(int(job.get("height", 1920)) * scale) // 2 * 2)
        job["fps"] = min(int(job.get("fps", 30)), 24)
        job["duration"] = min(float(job.get("duration", 5)), 8)

    if engine == "ffmpeg":
        run([sys.executable, ROOT / "engines/ffmpeg/render.py",
             "--job", job_path, "--output", output,
             "--width", job["width"], "--height", job["height"],
             "--fps", job.get("fps", 30), "--duration", job.get("duration", 5),
             "--background", job.get("background", "#10131f"),
             "--accent", job.get("accent", "#d8bd83"),
             "--headline", job.get("headline", job.get("title", "VIDEO")),
             "--subtitle", job.get("subtitle", "")])
    elif engine == "blender":
        env = os.environ.copy()
        env.update({"STUDIO_OUTPUT": str(output), "STUDIO_WIDTH": str(job.get("width", 1280)),
                    "STUDIO_HEIGHT": str(job.get("height", 720)), "STUDIO_FPS": str(job.get("fps", 24)),
                    "STUDIO_DURATION": str(job.get("duration", 4))})
        run(["blender", "-b", "--python", ROOT / "engines/blender/render.py"], cwd=ROOT, env=env)
    elif engine == "manim":
        media = ROOT / "output/manim-media"
        env = os.environ.copy()
        env.update({
            "STUDIO_DURATION": str(job.get("duration", 5)),
            "STUDIO_HEADLINE": str(job.get("headline", job.get("title", "IDEA → MOTION"))),
            "STUDIO_SUBTITLE": str(job.get("subtitle", "A visual story, built frame by frame.")),
            "STUDIO_BACKGROUND": str(job.get("background", "#10131f")),
            "STUDIO_ACCENT": str(job.get("accent", "#d8bd83")),
        })
        run(["manim", "-ql" if args.quality == "preview" else "-qh",
             "--resolution", f"{job.get('width', 1280)},{job.get('height', 720)}",
             "--fps", str(job.get("fps", 30)),
             "--format", "mp4",
             "--media_dir", media, ROOT / "engines/manim/scenes.py", "StudioScene"],
            cwd=ROOT, env=env)
        candidates = list(media.rglob("StudioScene.mp4"))
        if not candidates:
            raise SystemExit("Manim completed but StudioScene.mp4 was not found.")
        shutil.copy2(max(candidates, key=lambda p: p.stat().st_mtime), output)
    elif engine == "remotion":
        remotion_dir = ROOT / "engines/remotion"
        props_path = out_dir / f"{job_path.stem}-{engine}.props.json"
        props = {
            "headline": job.get("headline", job.get("title", "MAKE IT MOVE")),
            "subtitle": job.get("subtitle", "A visual story, built frame by frame."),
            "accent": job.get("accent", "#d8bd83"),
            "background": job.get("background", "#10131f"),
            "brand": job.get("brand", "CHATGPT VIDEO STUDIO"),
        }
        props_path.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")
        try:
            run(["npx", "remotion", "render", "src/index.tsx", "StudioVideo", output,
                 "--codec", "h264", "--width", job.get("width", 1080),
                 "--height", job.get("height", 1920), "--fps", job.get("fps", 30),
                 "--duration", int(float(job.get("duration", 6)) * int(job.get("fps", 30))),
                 "--props", props_path], cwd=remotion_dir)
        finally:
            props_path.unlink(missing_ok=True)

    if not output.exists() or output.stat().st_size < 1024:
        raise SystemExit(f"Render output missing or suspiciously small: {output}")
    print(f"RENDER_OK={output} ({output.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
