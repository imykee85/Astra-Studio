# Astra 6.3 with Advanced Data Analysis

`astra_ada.py` sends instructions (and optional files) to `gpt-6.3-astra` with the code interpreter on, and saves whatever files Astra makes.

```bash
python3 tools/astra_ada.py "Make a 3 second title card" logo.png --out out
```

- Needs an OpenAI key: `OPENAI_API_KEY`, or an environment that adds the key to requests itself.
- Each run costs money: tokens ($8 per million in, $40 per million out) plus the container ($0.03 at 1 GB, more for `--mem 4g/16g/64g`).
- Tested once (2026-12-23): Astra had ffmpeg and headless Chromium, and rendered a 3 s 720x1280 MP4 for about $0.11.
- Uploaded files stay in the OpenAI account until deleted there.
