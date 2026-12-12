# Visual doctrine for the Visualist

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

For paired outcomes compare direct position on a common scale with length or another suitable encoding. Check both directions, denominators and the components of any total. Make a measured zero conspicuous at the baseline and visually distinct from missing or unmeasured values. Test the actual figure at column width and without color. Avoid a claim of print inspection based only on source code.

## Compare visual arguments

Before a teaser, method overview or core innovation figure, develop **at least two distinct compositions**. Identify a real figure that solved a related problem, record its version and panel, and explain the transferable visual idea. When none is accessible, disclose the gap and work from authorized source geometry. Do not count recoloring, relabeling or moving the legend as alternatives.

For instance, compare an aligned pair of camera views that reveals the effect of a fold with a single cutaway that traces exactly which rays the fold intercepts. The pair lets a reader experience the change. The cutaway explains its cause. Pick the view that answers this paragraph’s question. Preserve the other option for comparison.

## Prompt, inspect, revise

Write a separate English image prompt per composition with the permitted source assets, composition, invariant relationships, reading order, visual constraints, reserved overlay locations and forbidden content. Keep changing numbers and results out of prompts. Keep scientific geometry, data, type and equations under deterministic control. Use the image model for composition or illustrative assets only.

**Example prompt for a concept preview**

> Compose a wide, white-background scientific illustration of a camera viewing a folded sheet. Use the supplied camera and folded-sheet references. Keep the same camera height, lens direction, fold and lighting across two aligned views. In the left view, the near fold conceals the far edge. In the right view, shift the camera sideways to reveal the far edge. Make the occluding edge the visual focus. Use quiet neutral surfaces, realistic contact shadows and clear empty space above the fold for later annotations. Render no text or marks. Do not add diagrams, boxes, glowing effects, icons, labels, numbers or results.

Check the views against real or constructed geometry. Add exact sight lines from the verified geometry in a separate overlay. The optional label budget here is “Visible edge” and “Hidden edge”. If geometry is insufficiently constrained, use the accurate source render directly. A generated scene cannot verify visibility.

- Use an available, authorized image renderer for the requested preview. Record the actual renderer separately from the model directing the composition. If prohibited, unavailable or unsuitable, compose a draft from permitted originals where possible. Otherwise deliver the prompt, layout and missing inputs. Do not claim generation, insertion or inspection without the artifact. Keep restricted assets out of unauthorized services.
- Mark **every synthetic photo** visibly on the preview with `Synthetic placeholder — replace` and log the replacement needed. Use placeholders only for composition. Never present them as real biology, hardware, flight or measured evidence.
- Inspect the actual returned image. Check physical fidelity, inputs, hidden information, viewpoints, labels and omissions against sources, then hierarchy, whitespace and the deletion test. Reject reversed arrows, guessed geometry or invented sensors even in attractive drafts. Revise the prompt or composition for the specific defect and recheck.
- Insert the reviewed preview in a working draft when authorized. For LaTeX, use a versioned file, a stable label, a caption and a text callout. Compile and inspect the page at reading size. Keep preview and submission builds distinct. Iterate until the science and visual reading agree, or report the precise blocker.

## Independent readings

Give the actual alternatives and sources to the Visualist and Scientist separately. Have the Visualist report the eye’s first inference, compare the alternatives at print size and reject a card wall even if all labels fit. Have the Scientist reconstruct the relation from the image and check its geometry, units and provenance against the method. Give the Editor the selected preview in its working page. Read the surrounding paragraph without the image, then with it. Identify the extra understanding the image earns. For evidence, check the plotted contrast and denominator independently against the data, then read the final page.

If the composition obscures the relation, return to alternatives. If one arrow is wrong, fix that arrow and recheck the affected claim. If the paragraph explains the image twice, let the Editor remove the duplication. Keep reviewer notes outside the caption. A text-only model without image access cannot certify visual inspection.

## Author decision and delivery

Show the in-paper preview and request explicit author confirmation for that version before creating an editable conceptual or illustrated setup figure. Silence, a successful review and approval of the outline do not count. Continue unrelated writing and evidence plots while approval is pending. A changed composition needs renewed confirmation. Reuse an existing explicit approval of the same design.

After confirmation, reconstruct in Draw.io with editable geometry, labels, connectors and grouped source assets. A flattened preview embedded in a diagram is insufficient. Replace synthetic photos with matching, licensed authentic originals before removing the marker or exporting final art. Retain a synthetic explanatory illustration only when permitted by the current venue and clearly disclosed. If policy is unknown, resolve it before final inclusion. Recheck replacements against the approved design. Preserve evidence layers unchanged.

Edit the source and regenerate the export together. Compare the approved view, editable source, export and active compiled page. Inspect [printed-size checks](figures-tables.md) after each material change. State exactly which artifact and checks remain pending.

## Bind the decisions to the art

For ongoing projects extend the [notebook](notebook.md) array in `.academic-writer/figures.json`. Keep stable IDs, project-relative paths and versioned previews. Retain real origins, rights and transformation details in the source record. List local inputs that must independently invalidate reviews in `inputs`. Use one row per figure. This example shows a working concept before approval. Replace all example values with actual observations and leave unperformed steps blank.

```json
[{
  "id": "fold", "kind": "concept", "purpose": "innovation",
  "reference": "Paper R3, publisher edition, Fig. 2b, paired sight lines",
  "source": "art/origins.md", "inputs": ["art/fold.obj"],
  "candidates": [
    {"layout": "Aligned camera pair", "prompt": "art/pair.txt", "renderer": "CAD", "preview": "art/pair-v2.png", "synthetic": "none"},
    {"layout": "Cutaway with exact rays", "prompt": "art/cut.txt", "renderer": "CAD", "preview": "art/cut-v1.png", "synthetic": "none"}
  ],
  "preview": "art/pair-v2.png", "preview_page": "art/draft-p2.png",
  "reviews": {"visualist": "notes/layout.md", "scientist": "notes/geometry.md", "editor": "notes/reading.md"},
  "review": "The paired view exposes the hidden edge at column size.", "decision": "accept",
  "review_sha256": "", "approval": "", "approval_sha256": "",
  "editable": "", "synthetic": "none", "final": "", "page": "", "render_check": "", "render_sha256": ""
}]
```

- Set `purpose` to `teaser`, `overview`, `innovation` or `support`. One composition suffices for supporting art. Record `reference_gap` if an exemplar was inaccessible. Each preview needs its own layout, English prompt file, actual renderer, preview path and `synthetic` status. For a synthetic photo use `placeholder` with `marker` equal to the visible warning above.
- For illustrated setup add `production: "illustration"` and follow the same preview path. For direct setup set `production` to `photo`, `cad` or `simulation`. For evidence set it to `plot` or `extraction` and point `editable` to the plot script or faithful extraction record. For direct setup and evidence omit candidates and preview fields, use `synthetic: "none"`, supply the actual final export for review and skip the editing decision.
- Link three distinct review outputs. Each can cover multiple figures if clearly located. Set `decision` to `accept` only after addressing material problems. Never accept solely to satisfy software.

Run [figure_review.py](../scripts/figure_review.py) with the existing project root. Omit `--id` for all entries.

```bash
python3 "$SKILL/scripts/figure_review.py" --root "$PAPER" --id fold --stage preview
python3 "$SKILL/scripts/figure_review.py" --root "$PAPER" --id fold --stage edit
python3 "$SKILL/scripts/figure_review.py" --root "$PAPER" --stage final
```

1. After inspecting the actual items, record the returned `review_sha256` for the selected inputs and reviews. Rerun to verify. Request the author’s decision on the exact preview in context.
2. Only after explicit confirmation set `approval` to `approved art/pair-v2.png | <actual decision locator>` and `approval_sha256` to that file’s `preview_sha256`. Require `editable_allowed` before reconstruction. Changing the preview file or path voids approval. Revisit changed scientific content with the author even if the preview looks unchanged.
3. Add the Draw.io `editable`, distinct `final` export, inspected manuscript `page` file and `render_check` describing page, size and findings. For a replaced placeholder, record the authentic `replacement` path and `rights`. Set final `synthetic` to `none` or to `illustration` with `disclosure` and `policy` basis when retaining permitted explanatory artwork.
4. Record `render_sha256` after inspecting the exact export on the delivered page. Recheck stale dependencies before renewing either digest. Verify every actual manuscript figure against this list. The read-only helper checks files and declared decisions. Human inspection must establish originality, actual approval, scientific accuracy, visual quality, rights and complete coverage.
