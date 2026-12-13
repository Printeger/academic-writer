# Writing together · 0.7.2

The author knows what they developed and what experiments they plan. Start there. When asked to write, help them communicate the most compelling idea in their own work. Show the concrete decision that became possible, how the method works, or the observation worth remembering. The original writer keeps the last word on style. No researcher has to defend the study to start writing. Use the separate review route only for requested critiques.

## Preparing an abstract

Use the manuscript language and topic constraints. Prepare a private UTF-8 JSON object with six fields. The first three are strings. The other three are nonempty mappings from location to text. For example:

~~~json
{
  "audience": "Robotics researchers",
  "question": "How can a mobile robot anticipate a loss of visibility?",
  "format": "One paragraph in English, at most 150 words.",
  "author_facts": {"design": "We predict when passing pedestrians will hide visual landmarks and rank routes by total time without a visible landmark."},
  "claim_conditions": {"experiment": "The simulated comparison with shortest paths is planned."},
  "audit_only": {"status": "No outcomes collected."}
}
~~~

Provide actual source material including relevant comparisons and exceptions. With an open question hide prior abstracts and titles during independent drafting. Keep a locked question intact. The writing team sees the first five fields. The Scholar can also check the last field. Study planning is a valid input. Write the contribution and purpose, reserve a place in the working notes for future results and use --planned.

From the installed skill directory:

~~~sh
python3 scripts/authorship.py material.json edition
python3 scripts/authorship.py material.json edition --authorized
python3 scripts/authorship.py material.json edition --replay
~~~

The first command previews locally. Live work needs an authenticated AGY CLI and authorization for this material. Replay makes no service calls. Repeating an authorized run resumes valid records. Keep the same flags and directory for one edition. Use a new directory for changed inputs. All stored briefs, mappings and notes are private. After an interruption confirm the process has ended before moving abandoned locks from active into a separate record.

- Discovery, invention and narrative authors use Neon high, Hydrogen high and Neon medium. Each records their intent and independently writes a whole draft.
- A corresponding author on Neon xhigh chooses one anonymous argument, identifies what deserves emphasis and offers cuts. No veto or prediction of journal acceptance. The same winning role in a fresh session receives its intent, draft, source material and advice. No splicing of competing drafts.
- Optional --reader adds Carbon medium impressions. --practice takes title-free excerpts and an original with source and text, as in the [previous guide](authorship.md). --cases DIRECTORY GENRE ISSUE retrieves the matching confirmed author decisions. All enter revision only.
- The source Scholar on Neon high checks only concrete factual discrepancies, inventions and citations. For --references supply a private JSON mapping of citation IDs to inspected bibliographic records and passages. Look up primary sources separately when asked to verify references. The helper checks against supplied material and cannot establish that an unseen work does not exist.
- Inspect writing.json for the prose before copy edits, applied changes, author intention and unresolved notes. Do not silently accept a wrong correction. Missing evidence alone never discredits the researcher's own claim. Give the writer their text, keeping any genuine outstanding source questions separate. No routine limitation paragraphs or extra studies.

The default abstract path is separate from legacy --legacy runs. For a commissioned illustration, start [visual planning](figure-production.md) as soon as the paper's main idea is clear. For full papers use these principles chapter by chapter. The executable three-author route targets abstracts.
