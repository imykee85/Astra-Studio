# Astra Studio: Phase 0 plan

Status: proposed, awaiting approval. No code, dependencies or paid calls yet.
Source brief: Motion Studio blueprint.

## 1. Repository state

- `main` holds only `README.md`. Phase 0 starts from an empty repo.
- Layout follows the blueprint (section 10), created in Phase 1 and not before.

## 2. Astra model (must be verified before use)

Sources disagree on the ID, so nothing is hard-coded yet:

- `gpt-6.3-astra`: listed as flagship on the models page and used in the quickstart.
- `gpt-6-astra`: named in the GPT-6 announcement and model guidance.
- `gpt-6.2-astra`: an earlier release.

Verification steps, using the owner's API key stored as a cloud environment secret:

1. `GET /v1/models` to see which Astra IDs the account can use.
2. Confirm the endpoint and request shape from the official docs (Responses API expected).
3. Confirm image and video input support, rate limits, context limits and prices.
4. Record the results and documentation links in `docs/model-integration.md`.

If the requested model is not on the account, stop and report. Do not substitute another model.

## 3. Environment checks (Phase 1)

- Node.js and npm versions.
- FFmpeg availability.
- Headless Chromium for Remotion rendering.
- Memory, CPU and disk limits.
- Outbound network rules for the OpenAI API.
- How a rendered MP4 can be previewed from an iPhone.

## 4. Architecture

- Remotion (React compositions, frame-accurate rendering) as the core.
- GSAP, Three.js, SVG and Lottie only where a scene needs them.
- FFmpeg for encoding, audio mixing and aspect-ratio conversion.
- A thin Astra client in `src/integrations/openai/`, server-side only.
- A Production Mode Controller that stores the mode per project (Claude-led, collaborative, Astra-led) and allows task-level overrides. It routes requests and is not an agent.

## 5. Mobile preview (decision needed)

- A. Hosted preview with access control. Needs approval because it adds paid or shared infrastructure.
- B. Private link to a render in cloud storage. Needs a storage choice.
- C. Commit MP4s to Git. Rejected: the blueprint forbids large binaries in Git.

Recommendation: A, after checking cost and access rules.

## 6. Security

- API keys in cloud environment secrets only. Never in Git, `CLAUDE.md`, logs or previews.
- `.env*` ignored, except `.env.example`.
- Model calls only from server-side code.
- Project assets are sent to an external model only with the owner's approval.

## 7. Costs and risks

- OpenAI API usage is billed per call; the integration will show estimated cost before any paid call.
- Rendering CPU time scales with duration and resolution. Previews render at low resolution first.
- Remotion licensing to be checked before choosing the render deployment.
- Music and sound only from assets with a confirmed licence.

## 8. Phase 1 steps (after approval)

1. Add `package.json`, `tsconfig.json`, `.gitignore`, `.env.example`.
2. Install Remotion and a minimal composition.
3. Render one test video in the cloud environment.
4. Verify the preview method on an iPhone and document it in `docs/setup.md`.

## 9. Approvals needed

- Approve this plan.
- Provide the OpenAI API key as a cloud environment secret (never in chat).
- Choose the preview option in section 5.

## 10. Production modes

The user chooses the mode for each project or task. No mode is permanent. Claude can switch modes on request, and a task-level choice does not change the project's default.

- **Mode A, Claude-led:** Claude does the creative and technical work. Astra is used only when you ask for it.
- **Mode B, Collaborative:** Claude and Astra share the work, and you decide which one handles each task. For example, Astra critiques a storyboard, or Claude builds the animation and Astra reviews a preview.
- **Mode C, Astra-led:** Astra gives the instructions. Claude passes them to you and returns Astra's results to you. Claude does not carry out the work itself.

**Open question on Mode C:** the blueprint's text says Claude executes Astra's instructions (files, tools and rendering) and returns the results to Astra, so Astra can review and direct the next step. The description above is the simpler version: Claude only relays. Confirm which one applies before building Mode C.

**Rules that apply in every mode:**
- Astra is called only when you ask, or when you approve a proposed call. Claude never makes a paid call on its own.
- Each Astra call shows its estimated cost first.
- If the model or a call fails, Claude reports the error. It does not switch to another model silently.
