# Visualist • from idea to printed page

Start with [the figure storyboard](figure-narrative.md). Follow the requested stage. A prompt request ends with the prompt. A review leaves files unchanged. For a full paper, plan figures before prose and place previews near their first substantive use. Reuse the active paper’s figure tree and visual conventions.

## Choose a production path

| Kind | What belongs in the figure | How to produce it |
|---|---|---|
| `concept` | Problem, theory or mechanism. Show geometry, illustrative motion, direction units without activation, or an authentic raw input slice. | Design an image prompt, generate a composition preview where allowed, verify and iterate in the manuscript, then seek author approval before Draw.io reconstruction. |
| `setup` | Apparatus, viewpoint, scene, scale, calibration or experimental arrangement only. | Use real photography, accurate CAD or frozen simulation assets. Label a schematic as such. Follow the preview and approval path for illustrated layouts. |
| `evidence` | Measured outcomes, result heatmaps, statistics, performance values, archived control trajectories or activation patterns. | Use traceable inputs and reproducible plotting or faithful extraction per [figures and tables](figures-tables.md). Never ask an image model to draw or retouch a result. No illustration approval is needed to plot real data. |

Keep outcomes out of concept and setup panels. Check every arrow, visible input, tensor size, unit and variable against the relevant method or frozen implementation. Show an analytical bound from its actual derivation with exact tools. Keep forecasts distinct from measured estimates. Link roles with a text reference when readers need both.

## Design with the eye first

1. Inspect analogous figures at actual paper size and use the paper’s figure style decisions. Name the first thing a reader should see, the relation they should infer and the most likely wrong reading. Set final width, aspect ratio, viewpoint, alignment, type and color meanings.
2. Gather authorized originals. Prefer real biological and hardware photos, accurate CAD, actual simulation geometry and sensor viewpoints. Preserve the physical relation, coordinate frame, orientation, visibility, scale and correspondences across panels. Distinguish observation, estimate, simulation and illustration. Represent memory, networks and optimization with simple vector structure. Do not invent physical machinery for them.
3. Use open space, aligned parts and short connectors. Reserve structural boxes for indispensable training/deployment separation or true tensor outlines. Preserve meaningful geometry such as candidate landing disks, constraint planes and directional cells. Remove module walls, text cards, icons, cartoons, stick sketches, decorative springs, glowing pipes, portals, neon and other unjustified effects.
4. For concept panels budget **2–4 short English labels at most**, fewer or none when clear. Prefer geometry. Allow one indispensable short relation or necessary variables. Keep scientific marks such as angles, axes, scales and panel letters where needed. Keep titles, explanatory prose, references and captions in the manuscript. Technical prompt instructions are never a text inventory.
5. Run the **Deletion Test**. Remove each element in turn. If losing it costs no mathematical, physical, sensor, system or interpretive information, omit it.

## Prompt, inspect, revise

Write a specific English image prompt with the permitted source assets, composition, invariant relationships, reading order, visual constraints, reserved overlay locations and forbidden content. Keep changing numbers and results out of prompts. Keep scientific geometry, data, type and equations under deterministic control. Use the image model for composition or illustrative assets only.

**Example prompt for a concept preview**

> Compose a wide, white-background scientific illustration of a camera viewing a folded sheet. Use the supplied camera and folded-sheet references. Keep the same camera height, lens direction, fold and lighting across two aligned views. In the left view, the near fold conceals the far edge. In the right view, shift the camera sideways to reveal the far edge. Make the occluding edge the visual focus. Use quiet neutral surfaces, realistic contact shadows and clear empty space above the fold for later annotations. Render no text or marks. Do not add diagrams, boxes, glowing effects, icons, labels, numbers or results.

Check the views against real or constructed geometry. Add exact sight lines from the verified geometry in a separate overlay. The optional label budget here is “Visible edge” and “Hidden edge”. If geometry is insufficiently constrained, use the accurate source render directly. A generated scene cannot verify visibility.

- Use an available, authorized image renderer for the requested preview. Record the actual renderer separately from the model directing the composition. If prohibited, unavailable or unsuitable, compose a draft from permitted originals where possible. Otherwise deliver the prompt, layout and missing inputs. Do not claim generation, insertion or inspection without the artifact. Keep restricted assets out of unauthorized services.
- Mark **every synthetic photo** visibly on the preview with `Synthetic placeholder — replace` and log the replacement needed. Use placeholders only for composition. Never present them as real biology, hardware, flight or measured evidence.
- Inspect the actual returned image. Check physical fidelity, inputs, hidden information, viewpoints, labels and omissions against sources, then hierarchy, whitespace and the deletion test. Reject reversed arrows, guessed geometry or invented sensors even in attractive drafts. Revise the prompt or composition for the specific defect and recheck.
- Insert the reviewed preview in a working draft when authorized. For LaTeX, use a versioned file, a stable label, a caption and a text callout. Compile and inspect the page at reading size. Keep preview and submission builds distinct. Iterate until the science and visual reading agree, or report the precise blocker.

## Author decision and delivery

Show the in-paper preview and request explicit author confirmation for that version before creating an editable conceptual or illustrated setup figure. Silence, a successful review and approval of the outline do not count. Continue unrelated writing and evidence plots while approval is pending. A changed composition needs renewed confirmation. Reuse an existing explicit approval of the same design.

After confirmation, reconstruct in Draw.io with editable geometry, labels, connectors and grouped source assets. A flattened preview embedded in a diagram is insufficient. Replace synthetic photos with matching, licensed authentic originals before removing the marker or exporting final art. Retain a synthetic explanatory illustration only when permitted by the current venue and clearly disclosed. If policy is unknown, resolve it before final inclusion. Recheck replacements against the approved design. Preserve evidence layers unchanged.

Edit the source and regenerate the export together. Compare the approved view, editable source, export and active compiled page. Inspect [printed-size checks](figures-tables.md) after each material change. State exactly which artifact and checks remain pending.

## Record only what happened

For ongoing projects use the `.academic-writer/figures.json` array with one record per stable ID. Resolve source, preview and final paths from the paper project root. Use a new preview path for each revision. Never overwrite an approved preview. Keep supporting briefs, prompts, source details, prior decisions and versions in the existing figure tree or under `figures/`. Link any existing provenance manifest. Keep blank fields for missing steps.

| Fields | What to record |
|---|---|
| `id`, `kind`, `source` | Stable ID, production path and input or provenance locator. Track origin, rights, frozen version, SHA-256 of actual local inputs, transformations, generator or script, and authorizations in supporting records. |
| `preview`, `review`, `approval` | Versioned preview path, actual visual review and fixes with that revision locator, explicit author decision tied to that preview. Leave approval empty until accepted. |
| `synthetic`, `disclosure` | Use `none`, `placeholder` or `illustration`. Any placeholder takes precedence. Record replacement needs or permitted retained use, location of disclosure and policy basis. Preserve earlier provenance after replacement. |
| `final`, `render_check` | Final export path and actual check of that export in the inspected manuscript version, with its page, size and result. Clear stale checks when inputs, layout or output change. A path alone cannot prove the page was inspected. |

For a confirmed concept, set `approval` to `approved <preview> | <author decision locator>` with the exact relative preview path. For example, a decision recorded against `figures/previews/occlusion-v3.png` would use `approved figures/previews/occlusion-v3.png | decisions.md#occlusion-v3` only if that author decision exists. Record the SHA-256 of the exact approved preview in `approval_sha256` and the editable project-relative path in `editable`. Clear approval, hash, editable, final and render checks for a changed preview. Use [the notebook](notebook.md) for tracking. For illustrated setups also use a preview and the same decision record. For evidence, track the data manifest or data as source and the plot script via editable or a tracked file.
