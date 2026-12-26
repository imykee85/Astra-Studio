# Storyboard to Video

A workflow to turn an idea into a cinematic video: plan it, block it out in 3D, animate and
correct it scene by scene, then generate the realistic version with Seedance. Not built into
Eclipse yet.

## Process

1. **Break down a reference (optional).** Analyse a reference video for its length, shots, pacing
   and transitions. Borrow the structure, not the content.
2. **Describe the idea.** The person explains it and adds reference pictures. Agree the length.
   Answer with a shot table: time, shot, camera, transition.
3. **Blockout storyboard.** Build one simple 3D world and render a still per shot, with time and a
   one line description, covering the full length. Judge framing and order, not looks.
4. **Animate one scene at a time.** Render a short moving clip per scene and get an OK before the
   next.
5. **Iterate.** Change only what the person names and re-render only that scene.
6. **Join** the approved clips into one full blockout video.
7. **Generate with Seedance**, scene by scene: the blockout clip as the reference video (camera and
   timing), pictures as references (looks), and a prompt. Show the price first, draft before final,
   then join and add sound.

Steps 1 to 6 cost no generation credits.

## Rules for good results
- Show movement as a clip; stills cannot show a camera move.
- A screen recording of the wanted camera move beats a written description.
- Keep the approved scene unchanged when only the camera or length changes.
- Check nothing blocks the lens and real-world details are right before showing a clip.
- Add no on-screen graphics or mock-ups unless asked.

## Prompt shape for step 7

> Follow the camera movement, framing and timing of video 1. Replace its simple shapes with a
> photoreal scene: [object] is image 1, [place] is image 2. [Look, light, weather.]
> [What happens, second by second.] [Sound.] Do not copy the flat look of video 1.

## Skills, repos and tools

| Used for | Tool | Where from |
|---|---|---|
| Reference breakdown | rea-video (skill and Python tool) | github.com/JuneYaooo/rea-video; a copy is in `core/skills/builtin/rea-video/` |
| Frames, contact sheets, joining clips | ffmpeg, ffprobe | system tools |
| 3D blockout and animation | Three.js 0.185.1 | taken from the video-shotcraft kit's `node_modules` |
| Rendering stills and frames | Playwright with headless Chromium (SwiftShader, no GPU) | pre-installed |
| Scene code and patches | HTML, JavaScript, Python, written by the assistant | made for the job |
| Camera move reference | ShotMap screen recording | Eclipse |
| Final video (step 7, not run yet) | Seedance 2.5 | Eclipse Video Studio or Higgsfield |

Not used: Blender, and no image or video generation in steps 1 to 6.

## Limits
- Blockout models are rough; they guide position and movement only.
- Seedance 2.5 clips are 4 to 30 s; group shorter cuts into one clip or cut them in editing.
- Pictures of realistic people can be refused by the provider's privacy filter.
- Step 7 has not been tried with these blockouts.

## Missing in Eclipse
Shot table from an idea, a storyboard of stills, scene-by-scene approval with versions, edits to
one scene only, and one screen that generates each approved scene and assembles the film.
