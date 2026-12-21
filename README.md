# ChatGPT Video Studio

A free-first, cloud-only video production starter. ChatGPT acts as the creative director; GitHub stores the project; GitHub Actions runs rendering on GitHub-hosted runners. No local rendering or paid API is required.

## Included engines

| Engine | Best for | Notes |
|---|---|---|
| `ffmpeg` | Title cards, simple social clips, assembly and encoding | Default smoke-test engine; CPU-only |
| `blender` | 3D scenes, product shots, camera moves and animation | CPU rendering on standard hosted runners |
| `manim` | Math, science, diagrams and educational explainers | Community Edition |
| `remotion` | Typography, motion graphics, explainers and social videos | React-based; Chromium runs in the cloud |
| `auto` | Route from the job file | Uses `engine` in the job JSON |

The router is intentionally explicit. It never silently substitutes one engine for another.

## 1. Create the GitHub repository

Create a **new public repository** named `chatgpt-video-studio` under your GitHub account. Choose **Add a README: off** and do not add a license or `.gitignore` because those are already included here.

Upload the contents of this ZIP to the repository root (not the ZIP file itself). Keep the `.github` folder and its `workflows` subfolder.

## 2. Run the first cloud render

1. Open the repository on GitHub.
2. Select **Actions** and enable workflows if GitHub asks.
3. Open **ChatGPT Video Studio — Cloud Render**.
4. Select **Run workflow**.
5. Keep `project` as `jobs/hello.json`, `engine_override` as `auto`, and `quality` as `preview`.
6. Run it. The workflow uploads `output/` as a downloadable artifact named `video-output`.

The first test uses the FFmpeg engine and does not need any API key or secret.

## 3. Create a new video

Copy `jobs/hello.json` to a new JSON file, for example `jobs/my-reel.json`, and edit the text, duration, resolution, and engine.

Example job:

```json
{
  "title": "My cinematic title",
  "engine": "ffmpeg",
  "duration": 6,
  "fps": 30,
  "width": 1080,
  "height": 1920,
  "background": "#10131f",
  "accent": "#d7b56d",
  "headline": "A NEW CHAPTER",
  "subtitle": "A short cinematic title sequence"
}
```

Commit the new job file, then run the workflow and enter its path in `project`.

### Engine-specific starter files

- Blender: `jobs/blender-demo.json`
- Manim: `jobs/manim-demo.json`
- Remotion: `jobs/remotion-demo.json`

For Remotion, edit `engines/remotion/src/Root.tsx` and `engines/remotion/src/Video.tsx`. For Manim, edit `engines/manim/scenes.py`. For Blender, edit `engines/blender/render.py` to replace the procedural starter scene with your own scene.

## 4. Engine routing

`engine_override` in the workflow can be `auto`, `ffmpeg`, `blender`, `manim`, or `remotion`. `auto` reads the `engine` field in the selected JSON job. A mismatch or missing engine fails loudly.

## 5. ChatGPT production workflow

Give ChatGPT your brief, reference images, script, storyboard, aspect ratio, duration and target platform. Ask it to:
1. Turn the brief into a shot list and production plan.
2. Choose the correct engine and produce the job JSON / engine-specific source edits.
3. Keep all source assets in the repository and use license-safe assets.
4. Review the rendered MP4 artifact and propose precise revisions.
5. Change one production variable at a time and rerun.

ChatGPT can help author and revise repository files when the GitHub connection supports the required operation. The GitHub Actions workflow is the cloud renderer. A chat conversation itself is not a persistent render server.

## Free-tier and quality limits

- No paid API, paid renderer, paid stock asset, or local rendering is required by this starter.
- GitHub Actions limits, queueing, storage, and runner availability apply. Do not assume unlimited compute.
- The standard hosted runner is CPU-based for this workflow. Complex Blender scenes, high resolutions and long durations may be slow.
- Generative video models are not bundled as unlimited free services. Add generated footage only when you have a genuinely free allowance or supply your own licensed source footage.
- This is a starter production pipeline, not a guarantee that every conceivable video style can be rendered automatically. Some projects need custom engine code, assets, fonts, audio or manual art direction.

## Safety and repository visibility

This repository is public. Never commit API keys, personal data, private footage, or copyrighted source material you do not have rights to use. Store any genuinely required secret in GitHub **Settings → Secrets and variables → Actions**. The included examples require no secrets.

## Troubleshooting

- **Workflow not visible:** confirm `.github/workflows/render.yml` is on the default branch and Actions are enabled.
- **Artifact missing:** inspect the failed workflow step; the upload step runs even on failure to preserve logs/output when possible.
- **Manim missing LaTeX:** starter scenes avoid LaTeX dependencies. Install additional system packages only when your scene needs them.
- **Blender too slow:** use preview resolution / fewer frames first. The workflow intentionally does not pretend CPU rendering is a free GPU.
- **Remotion Chromium issue:** the workflow installs Remotion's browser dependencies through `npx remotion browser install chromium`.
