---
name: youtube-title-generator
description: Generate and rank 20 YouTube video titles from a video description. Use when Jeaviit provides a video description / topic and wants title options, or explicitly invokes /youtube-title-generator. Each title is scored on Curiosity, Specificity, and Emotion (5 points each, 15 total) and ranked highest-first.
disable-model-invocation: true
---

# YouTube Title Generator

Turn a video description into 20 ranked, click-worthy YouTube titles.

## Input

Jeaviit provides a **video description** — what the video is about. If no
description is given, ask for one before doing anything else. Optionally accept:
target audience, desired tone, browse vs search intent, or a competitor title to
beat.

## Step 0: Load context and references

Before writing anything, read:

- `context/Youtube.md` and `context/AIagency.md` — so titles match Jeaviit's
  actual positioning, audience, and the AI agency / voice-AI space. Pull in
  real verticals (HVAC, medspas, dental) and niche power words when relevant.
- `references/title-frameworks.md` — the plug-n-play title framework library.
  Use these as structural starting points; adapt the wording to the real video.
- `references/power-words.md` — emotional / authority / urgency / exclusivity
  power words. Use them to sharpen titles, don't spam them.

## How a title earns the click

Every title must trigger at least one of three emotions, or it won't get
clicked:

- **Curiosity** — opens an information gap the viewer needs to close. Start a
  story without finishing it; don't explain the whole video.
- **Fear** — a relevant, real mistake / warning / missed opportunity. Not
  clickbait negativity — that repels people.
- **Desire** — promises a result, transformation, or insider knowledge. Answers
  "what's in it for me?"

A title that triggers none of these needs a rewrite.

## Step 1: Generate 20 titles

Write 20 distinct titles for the described video. Rules:

- **Length: 7–11 words**, and **under ~55 characters**. YouTube truncates around
  55 chars on mobile (70%+ of views). Under 7 words feels vague; over 11 loses
  people.
- **Frontload the hook** — the strongest word, emotion, or curiosity trigger
  goes first, so a mid-scroll viewer who only catches the first half still
  knows why to click.
- **Open a curiosity loop** — hint at a result without revealing it, tease a
  story, imply a surprising discovery, ask an implicit question.
- **Take the search phrase and add heat** — keep the core topic clear, but add a
  result, promise, or stake. "How to stage a house for sale" → "How to stage a
  house that sells in the first weekend."
- **Use the frameworks** in `references/title-frameworks.md` — but rebuild each
  one around the real video, don't leave placeholders.
- **Cover a range of angles** so the 20 aren't variations of one idea:
  how-to / tutorial, result/outcome promise, mistake/warning, curiosity gap,
  numbered listicle, contrarian / myth-busting, personal story / case study.
- **Browse vs search** — if the description implies search intent (evergreen,
  keyword-driven), keep some titles clear and keyword-led. If browse intent
  (home feed, suggested), lean harder on curiosity and pattern interrupt. If
  unclear, ask, or split the batch and label which is which.
- No clickbait the video can't deliver. The title must match the description.
- No ALL-CAPS spam, no excessive punctuation. One emoji max, only if it fits.

## Step 2: Score each title

Score every title on three factors, **0–5 each**, total out of **15**.

- **Curiosity (0–5)** — Does it open a gap the viewer needs closed? A flat,
  fully-explained title scores low; an unfinished loop scores high.
- **Specificity (0–5)** — Concrete numbers, timeframes, names, outcomes,
  verticals. Vague scores low; "$0 to $10k in 90 days" scores high.
- **Emotion (0–5)** — Does it trigger fear, desire, surprise, urgency, or FOMO?
  Neutral / purely informational titles score low.

Be honest and critical — a spread of scores is more useful than inflating
everything to 13–15.

## Step 3: Rank and deliver

Sort all 20 titles by total score, **highest first**. Output a markdown table:

| Rank | Title | Curiosity | Specificity | Emotion | Total /15 |
|------|-------|-----------|-------------|---------|-----------|

After the table:

- Call out the **top 3** with one line each on why it works.
- Flag any tie at the top and recommend which to pick and why.
- If the strongest titles share a weakness (e.g. low specificity because the
  description has no numbers), tell Jeaviit exactly what detail to add to the
  description for a stronger batch.

## Quick checklist before delivering

Each title should pass: triggers curiosity/fear/desire · opens a loop · 7–11
words and under ~55 chars · strongest words frontloaded · uses niche power
words · written for the right traffic source (browse or search).
