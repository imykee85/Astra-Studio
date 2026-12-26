---
name: orbit-reveal
description: Use for the named Orbit Reveal or Hubble opening demo. Render an eight-second documentary intro with an animated seal, a subject cutout and a two-part quote.
---

This independent study is unofficial, not affiliated with NASA or @Whysaksham.
Read README.md here. Only render this single intro style. Leave other skills, installed defaults and existing outputs intact. Do not edit full documentaries, learn references or publish.
Check Node 22+, FFmpeg with libx264, ffprobe and Chrome or Edge. Ask before installing. Use this folder as KIT and the user project as the working directory. On first use run node "<KIT>/render.cjs" "orbit-demo.mp4" with the real KIT path. Pick unused output names.
For a custom brief, copy demo.json into the project. Adapt every text field to the supplied facts. Require a real attributed quote or the user's original copy. Never invent a quotation. Ask for a licensed transparent subject PNG if changing subject. Run node "<KIT>/render.cjs" "opening.mp4" "opening.json" "subject.png". Omit the last argument to retain the telescope.
Verify 240 frames at 30 fps and audio with ffprobe. Inspect frames 24, 67, 101, 170 and 230 for type fit, correct subject and quote. Return the MP4 path, credits and any limitations.
