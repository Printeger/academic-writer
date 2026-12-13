# Designing and producing figures

The Visualist participates in framing. Locate the first sentence where the reader needs to see a relationship. Decide which visual would explain it, what existing material can be reused and which panels would duplicate the text. Connect each proposed figure to a paragraph, its first callout, panel order and a caption. No obligatory illustration in a plain text abstract. If commissioned only to plan, deliver the plan.

Study relevant published figure pages with the Scholar. Record paper links, pages, figure numbers, first use, caption and the visual choice to transfer. Use authorized original pages. Render PDF pages with pdftoppm and examine the images, including neighboring text. An abstract or caption alone cannot establish a composition. Learn a visual principle and draw a new composition. Use the [figure storyboard](figure-narrative.md) and [visual guide](VISUAL_DOCTRINE.md). Do not copy a reference asset.

## Production from the skill directory

Use a fresh private edition for each version. Put the manuscript focus, section anchors, relevant figure locations, geometry, intended reading order and column width in brief.txt. Include reference identities. A PNG of existing artwork helps locate opportunities to simplify. With prior authorization to use the listed materials, the following runs the designer on AGY Neon high and the figure engineer on Codex Astra high.

~~~sh
python3 scripts/illustrate.py design art --brief brief.txt --image paper-page.png --image current.png --authorized
python3 scripts/illustrate.py draw art --brief directions.txt --data pairs.csv --authorized
~~~

Inspect design.json and supply the author's own clarifications in directions.txt. Check working paths printed by the commands. The designer uses local image reads. Codex runs in its own writable work folder with copies of the listed inputs. Do not attach third-party exemplar artwork to the rendering call. Use optional --image only for the author's own assets. Without --data create just a concept, reserving planned result panels. Data mode expects a concept and one quantitative figure. Use actual numeric inputs only. Preserve full grouped data, units, raw sources and rerun commands. For accurate diagrams and plots prefer editable vectors. For conceptual image previews follow the host image workflow and [art guidance](VISUAL_DOCTRINE.md).

On systems where writable CLI sessions are unavailable, use the same Codex model to return complete source. The source route sends the supplied CSV text and design, so use a suitably sized extract with all plotted rows. The host inspects the exact script, imports, input reads, output writes and geometry before executing it locally. Use the digest printed by source. Never run arbitrary unchecked code.

~~~sh
python3 scripts/illustrate.py source art --brief directions.txt --data pairs.csv --authorized
python3 scripts/illustrate.py render art --reviewed-sha256 "$reviewed_digest"
python3 scripts/illustrate.py inspect art --brief brief.txt --image art/rendered/concept.png --image art/rendered/evidence.png --authorized
~~~

The host render path creates a separate rendered directory and never overwrites an earlier rendering. The direct path prints its own work directory. Source and design commands without --authorized verify prior receipts offline. For a second edition add --refine to source or draw to include the inspected feedback, then use --refine on render for the new source. Retain failed attempts. An instruction, script or log alone does not establish that the files exist or reproduce.

Inspect the actual pictures and the manuscript page. Check panel references, symbol and color continuity, legibility, input-to-point correspondence and labels. If merging is requested insert callouts, captions and vector PDFs in a working copy. Compile, inspect the page at reading size, and return the source, figure files, data provenance and preview.
