---
name: comment-analysis-report
description: Fetch YouTube comments from competitor channels (and Jeaviit's own channel once it exists), mine them for content requests and audience pain points, and produce a styled PDF report of actionable video ideas. Use this whenever Jeaviit asks to analyze YouTube comments, find content ideas from comments, see what his audience or competitors' audiences are asking for, run a comment analysis, or generate a comment analysis report — even if he doesn't say "report" explicitly.
disable-model-invocation: true
---

# YouTube Comment Analysis Report

Mine YouTube comments for content ideas. The point is leverage: every comment
asking "how do I get clients" or "how do I build a voice agent" is a video
Jeaviit could make that already has proven demand. This skill fetches comments
from a fixed set of channels, finds the requests that align with his YouTube
purpose, and turns them into a ranked, sourced report — markdown plus a styled
PDF.

## Channels analyzed

Competitors (fixed list):

1. `@michtortiyt`
2. `@nateherk`
3. `@LiamOttley`
4. `@Itssssss_Jack`
5. `@nicksaraev`

Jeaviit's own channel: **not created yet.** When it exists, add its handle as
the first entry in the `CHANNELS` list below and it will be fetched and
reported first. Until then, run with the 5 competitors only.

```
CHANNELS = [
  # "@jeaviitOwnHandle",   <-- uncomment and set once the channel launches
  "@michtortiyt",
  "@nateherk",
  "@LiamOttley",
  "@Itssssss_Jack",
  "@nicksaraev",
]
```

## What counts as a relevant comment

A comment is **relevant** if it asks for help, advice, or information that
aligns with Jeaviit's YouTube purpose — the AI agency / AI automation / voice
AI space. Read `context/Youtube.md` and `context/AIagency.md` first so the
filter matches his actual positioning. Treat these as relevant:

- "How do I get / find my first clients?" — outreach, lead gen, sales
- "How do I build [a voice agent / this automation / this workflow]?"
- "How do I deliver / fulfill / onboard clients?"
- "What niche / automation should I pick? What actually sells?"
- "What tools / pricing / tech stack do you use?"
- Confusion, blockers, or pain points someone hit trying to do agency work

Ignore pure praise, spam, off-topic chatter, and generic "great video"
comments. Those are not content signals.

## Cost guardrail

This skill calls the YouTube Data API. Quota budget is **~65 units of the
10,000 daily limit** — do not exceed it. Expected cost for the 5-channel run:

- `fetch-channel-stats.ts`: 1 unit per channel = **5 units**
- `fetch-channel-comments.ts`: 9 units per channel (2 channel lookups +
  1 playlist + 1 videos.list for duration filtering + 5 comment fetches) = **45 units**
- **Total: ~50 units.** Adding Jeaviit's own channel later brings it to ~59.

Do not loop, retry on success, or fetch more than the 5 most recent videos per
channel. If a fetch fails, report the failure — do not silently re-run it.

## Process

### Step 1 — Set up paths

- Output directory: `Outputs\Youtube\comment-analysis-report\`
- Today's date in `YYYY-MM-DD` form (use the current date).
- Report file: `comment-analysis-report-YYYY-MM-DD.md`
- PDF file: `comment-analysis-report-YYYY-MM-DD.pdf` (same name, alongside)

### Step 2 — Fetch channel stats

From the `integrations` directory, run one command with every handle in
`CHANNELS` (one API call per channel, batched in a single process):

```
cd integrations
npx tsx youtube/fetch-channel-stats.ts @michtortiyt @nateherk @LiamOttley @Itssssss_Jack @nicksaraev
```

Save the JSON stdout to:
`Outputs/Youtube/comment-analysis-report/raw-stats-YYYY-MM-DD.json`

This gives the channel ID, display name, and subscriber count for each channel
— needed for the per-channel headers and the statistics table.

### Step 3 — Fetch comments per channel

For each handle in `CHANNELS`, run `fetch-channel-comments.ts` and save its
JSON stdout to its own raw file. Run them one at a time:

```
cd integrations
npx tsx youtube/fetch-channel-comments.ts @michtortiyt > "<output-dir>/raw-michtortiyt-YYYY-MM-DD.json"
npx tsx youtube/fetch-channel-comments.ts @nateherk    > "<output-dir>/raw-nateherk-YYYY-MM-DD.json"
... and so on for all 5 channels
```

Each file contains the 5 most recent videos with up to 50 comments per video,
ordered by YouTube relevance. The integration script writes progress to stderr
(harmless) and the JSON payload to stdout.

If a channel returns an error (handle not found, comments disabled on every
video, quota exceeded): note it, keep going with the others, and flag it
clearly in the final report. One failed channel must not kill the run.

### Step 4 — Analyze the comments

Read every `raw-*.json` file. For each channel:

1. Filter to **relevant** comments using the definition above. Across the 5
   videos there are up to ~250 raw comments — keep the ~200 most relevant; if
   fewer than 200 are genuinely relevant, keep only the ones that are. Do not
   pad with praise or off-topic comments.
2. Cluster the relevant comments into themes — recurring questions and pain
   points. Each cluster is a potential video idea.
3. Pick the **top 4 content ideas**, ranked by how often and how urgently the
   audience asks for them. Back each idea with real comment quotes (verbatim,
   never paraphrased) and their like counts. Prefer higher-liked comments —
   likes are a vote that other viewers want the same thing.

Then look across all channels for **cross-channel themes**: requests that show
up everywhere (strong, broad demand), and **underserved topics** — things the
audience asks about that none of these creators cover well. Underserved topics
are the biggest opportunities, because demand exists with no supply.

Quote integrity is non-negotiable: every quote in the report must exist in the
raw JSON with the like count shown. If you cannot find a real supporting quote
for an idea, the idea is not strong enough — drop it.

### Step 5 — Write the markdown report

Read `references/report-format.md` and follow that structure exactly — the PDF
generator depends on it. Write the report to:
`Outputs/Youtube/comment-analysis-report/comment-analysis-report-YYYY-MM-DD.md`

The report must contain:

- **Header** — generated date, channel/video/comment counts, a one-paragraph
  executive summary naming the single biggest opportunity.
- **Per-channel sections** — one `##` per channel (Jeaviit's own first once it
  exists, then competitors), each with the top 4 content ideas backed by
  quoted comments and like counts.
- **Cross-channel section** — common requests, underserved topics, and
  opportunities specific to Jeaviit's positioning.
- **Raw statistics table** — comment counts per channel.

Write in Jeaviit's direct, no-fluff style. Every idea must be actionable — a
video he could actually script — not a vague topic.

### Step 6 — Generate the PDF

Convert the markdown report to a styled PDF with the bundled script. It needs
Python 3 with `reportlab` installed (`pip install reportlab` — already done):

```
python .claude/skills/Major-youtube-skills/comment-analysis-report/scripts/generate_pdf.py "<output-dir>/comment-analysis-report-YYYY-MM-DD.md"
```

The script writes the PDF alongside the markdown with the same name and a
`.pdf` extension.

**Python path note:** the bare `python` command on this machine may resolve to
the Windows Store stub ("Python was not found...") instead of the real
interpreter. If that happens, use the full path — Python 3.13 is installed at
`%LOCALAPPDATA%\Programs\Python\Python313\python.exe`. From PowerShell:

```
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" "<full-path-to>\scripts\generate_pdf.py" "<full-path-to>\comment-analysis-report-YYYY-MM-DD.md"
```

If `reportlab` is missing the script prints the install command — run it, then
retry. Do not silently skip the PDF; the PDF is a required deliverable.

### Step 7 — Report back

Tell Jeaviit, concisely:
- Where the markdown and PDF were saved.
- How many comments were analyzed and how many were relevant.
- The single biggest content opportunity from this batch.
- Any channel that failed to fetch and why.
- Approximate API quota used.

## Notes

- The integration scripts live in `integrations/youtube/` and read
  `YOUTUBE_API_KEY` from `.env` at the project root. Never hardcode the key.
- `fetch-channel-comments.ts` is single-purpose (one channel per run) — loop it
  per channel, do not modify it to take multiple channels.
- Raw JSON files are kept in the output directory as the audit trail for the
  report's quotes. Do not delete them.
- Hidden subscriber counts: if `fetch-channel-stats.ts` returns
  `hiddenSubscriberCount: true`, use `—` in the table — never guess a number.
- This skill has side effects (API calls cost quota, files are written), so it
  is manual-invocation only via `/comment-analysis-report`.
