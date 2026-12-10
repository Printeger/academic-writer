# Observed tasks — v0.4.0

Date: 2026-12-02. Three original synthetic tasks were each executed once in a fresh writing context. Each fixed first output received a separate independent model review. No human expert validation or controlled old/new comparison was performed.

## First outputs and independent reviews

| Case | First output | Independent review |
|---|---|---|
| Mathematical and evidence audit | [Report](estimation-audit/review_report.md), [claim matrix](estimation-audit/claim_evidence_matrix.md) | [Review](reviews/estimation-audit/review.md), [evidence JSON](reviews/estimation-audit/review.json) |
| Manuscript revision and replies | [Manuscript](revision-followthrough/revised_manuscript.md), [replies](revision-followthrough/response_letter.md), [record](revision-followthrough/revision_record.md) | [Review](reviews/revision-followthrough/review.md), [evidence JSON](reviews/revision-followthrough/review.json) |
| Bilingual local style | [Passages](bilingual-style/revised_passages.md), [notes](bilingual-style/change_notes.md) | [Review](reviews/bilingual-style/review.md), [evidence JSON](reviews/bilingual-style/review.json) |

The reviews found support for the specified questions in these candidates and retained explicit limits on unobservable execution history and unavailable inputs. This is evidence about these outputs, not an aggregate scientific-quality score or proof of general effectiveness. Raw task records already state several important constraints.

## Provenance and locator mapping

[Run record](run-record.json) contains the protocol, first-output hashes and reviewer-artifact hashes. [Input fingerprints](input-fingerprints.json) cover twelve input files. [Skill fingerprints](skill-fingerprints.json) cover thirty-eight core files, excluding host UI metadata and icons. Output and review contents were copied byte-for-byte after delivery, with no editorial repairs or locator rewriting.

The original input bundles are [estimation-audit](../../inputs/estimation-audit/TASK.md), [revision-followthrough](../../inputs/revision-followthrough/TASK.md) and [bilingual-style](../../inputs/bilingual-style/TASK.md). References in review records to run-local `inputs/<case>/...` identify those bundles. References to run-local `outputs/<case>/...` identify the corresponding case folder in this archive. This mapping also applies when a review retains the original absolute workspace prefix. Line numbers refer to the unchanged files.

The main execution report is [validation](../../../../docs/validation-v0.4.0.md). The existing six v0.3.0 cases were not rerun in this iteration; their original observations remain in [the previous archive](../v0.3.0/README.md). No private manuscript, research data or real project record is included here.
