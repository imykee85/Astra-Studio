# Orbit Reveal

Make an eight-second 1080p documentary opening with a seal, expanding stars, a cutout and two moving quote cards. This is unofficial, not affiliated with NASA or @Whysaksham. The sample uses a new telescope illustration and original sound design. The long film, narration and archival footage are separate.

## First run

Use Node.js 22 or newer, FFmpeg with libx264 and ffprobe on PATH, plus Chrome or Edge. If needed set CHROME_PATH to the browser executable. Rendering uses a local loopback server and a temporary browser profile. No npm packages required.

Extract orbit-reveal into .agents/skills in a Codex project or .claude/skills in a Claude Code project. Check that SKILL.md sits directly inside orbit-reveal. Open a new session and ask "Use orbit-reveal to render the Hubble intro demo." Or run from the extracted folder

    node render.cjs orbit-demo.mp4

## Your version

Provide a tightly cropped transparent PNG of your subject, two short seal labels, a headline and a genuine quote with attribution. Use assets you have rights to share. Ask for Orbit Reveal with your material. Or copy demo.json to opening.json, edit it and run

    node render.cjs opening.mp4 opening.json subject.png

Keep the same array sizes. Limits in characters, including spaces

- upper and lower are the seal labels, 25 and 19.
- lead has three lines, 8 / 8 / 10.
- detail has four pieces, 16 / 14 / 6 / 8. The last two share a line.
- answer has two lines of up to 14 each.
- quote has six lines of up to 22 each. The first three and last three form separate cards. Keep them short enough to read.
- credit takes up to 32 characters.

Use Latin text. Animation, layout, duration and audio are fixed. Keep the output filename unique. Review the spelling and timing before posting.
