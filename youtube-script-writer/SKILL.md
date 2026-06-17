---
name: youtube-script-writer
description: Write a complete, retention-optimized long-form YouTube script for Jeaviit — hook, open loops, story intro, body, rehooks, and CTA. Invoked only via the /youtube-script-writer command. Built on Michele Torti's proven script structure and creator hook/scripting frameworks.
disable-model-invocation: true
---

# YouTube Script Writer

Turn a video topic into a full, ready-to-film YouTube script written in
Jeaviit's voice — engineered for the first-30-second drop-off, retention through
the body, and a CTA that converts to the mentorship/community or the AI agency's
done-for-you services.

## What this skill produces

A complete long-form script (default ~10–15 min, ~2000–2500 words) with: a hook
that confirms the title and opens a curiosity loop, an open-loop tension
builder, a foundation/story intro, a body of teaching sections each layered with
proof, rehooks every few minutes, an optional mid-roll CTA, a Link–Curiosity–
Promise closing CTA, and inline production notes.

## References — read these before writing

All three live in `references/`:

- **`script-writing-framework.md`** — the master framework: the 5-part
  structure, the layering method, point ordering, the reveal technique, the
  three biggest script mistakes, value-per-minute. Read fully.
- **`intro-framework.md`** — everything for the hook + intro: the first-5-seconds
  plot promise, the 3-step hook formula, hook styles, curiosity gaps, the USP,
  the 4 hook mistakes. Read fully before writing the hook.
- **`reference-scripts.md`** — three real Michele Torti scripts + analysis. The
  gold standard for tone, pacing, sub-structure, proof, and CTA shape. Mirror
  the *patterns*, never copy wording.

---

## Step 1 — Gather input

Ask Jeaviit for the **video topic/concept** (required). If not given, ask before
doing anything else. Optionally collect — and use sensible defaults if absent:

- **Target length** — short (5–7 min, ~1000–1500w), medium (10–15 min,
  ~2000–2500w, *default*), or long (20–30+ min, ~4000w+).
- **Key points to cover** — anything specific Jeaviit wants included.
- **Hook style** — question / shocking / story / preview (else pick by topic).
- **CTA goal & audience** — defaults below.

**Audience & CTA default logic** — decide from who the video targets:

- *Aspiring AI agency owners / people learning AI* → primary CTA = mentorship /
  coaching / community (note: paid community not built yet — point to the free
  Skool community and the mentorship video link). Secondary = next video.
- *High-ticket local businesses (HVAC, dental, medspa, home services)* → primary
  CTA = the AI agency's done-for-you services (GrowthOS — AI voice agents for
  missed calls, lead reactivation, speed-to-lead). Secondary = next video.

If the audience is ambiguous, ask which of the two it is.

## Step 2 — Load context

Read from the `context/` folder so the script matches Jeaviit's real voice,
audience, positioning, and credibility:

- `context/Youtube.md` — channel voice, content pillars, audience.
- `context/AIagency.md` — GrowthOS positioning, offers, verticals, real proof.
- `context/User.md` — personal details for credibility builders and authority
  statements (stats, story, milestones).

Use real numbers and real client/result details for proof and credibility
builders. Never invent stats — if a needed number isn't in context, ask Jeaviit
or leave a clearly marked `[INSERT: ...]` placeholder.

Then read all three files in `references/`.

## Step 3 — Build the audience avatar

From the context and the topic, define (briefly, internally — don't pad the
script with this):

- **Current state** — what the viewer is struggling with right now.
- **Pain points** — their specific frustrations.
- **Knowledge level** — what they already know vs. what they need taught.
- **Emotional journey** — the arc from start to end, e.g. Confusion →
  Understanding → Confidence → Excitement → Action.

Every section should move the viewer along that emotional arc.

## Step 4 — Write the hook (first ~30 seconds)

Apply `intro-framework.md` strictly:

- **Sentence one confirms the title** — deliver the promise immediately; ideally
  exceed it slightly.
- Build the curiosity loop with the **3-step formula**: context lean →
  scroll-stop interjection → contrarian snapback.
- **Credibility builder** *after* the value promise, never before — specific
  numbers from `context/User.md` + a relatability anchor ("starting with zero
  technical knowledge").
- **Value promise** — tell them exactly what they get; for listicles, make it
  multi-part (each part = a reason to stay).

Pick the hook style by topic: question (pain-point videos), shocking/hot-take
(contrarian), story (case study / journey), preview (tutorial / guide).

## Step 5 — Write the body

Open with **Part 2 open loops** (~20–30s in): lay out what's coming as
intriguing questions, not flat labels.

Then **Part 3 story intro** — install the foundation/belief before teaching
(framework, reframe, history, metaphor, or client story). Do not skip this; it
is what stops the video feeling like a shallow tip-dump.

Then the **main content**. Structure every teaching section as: open loop → why
it matters → what it is → how to implement → example/proof → transition.

Apply throughout:

- **Context before concept** — always explain *why* before *what*.
- **The reveal technique** — introduce each point by the problem it solves and
  the opportunity, *then* name it (see `script-writing-framework.md`).
- **Point ordering** — second-best point first, best point second.
- **The layering method** — 2–3 evidence types per major point (study / case
  study / stat / story / book / current event / personal story).
- **Rehooks** every 2–3 minutes — re-agitate the pain, open a fresh loop.
- **Pattern interrupts** every 2–3 minutes — b-roll, graphic, story, energy
  shift.
- For listicles, give every item an identical sub-structure (predictable rhythm
  lowers cognitive load) — e.g. problem → who → tools → pricing → named proof.

Watch for the three script mistakes while writing: bad story flow (cut every
non-essential line), comprehension (6th-grade words, short active sentences,
restate key ideas), speed-to-value (land value fast and often).

## Step 6 — Mid-roll CTA (only if 10+ min)

Place a natural mid-roll CTA around the ~40% mark: reference what was just
taught, mention the mentorship/community (or services) naturally, dated if it's
an event, single link, under ~20 seconds of script time, then hand straight back
to content ("now let's get back to the video").

## Step 7 — Closing & CTA

No wrap-up language, ever — no "hope that helped" / "those were the tips" /
"see you next time" before the CTA. Use the **Link–Curiosity–Promise** close:

1. **Recap** — 2–3 sentences max on the key takeaways.
2. **Link back** — reference the most impactful point of the video.
3. **Primary CTA** — mentorship/community *or* the AI agency's done-for-you
   services, per Step 1 audience logic. Frame mentorship as "watch the video in
   the first link, if it's a fit, apply."
4. **Secondary CTA** — next-video recommendation with a curiosity gap.
5. **Sign-off** — exactly: *"I really hope you found value from this video and
   I'll see you in the next one."*

Apply the 75/25 rule across videos — most videos should send to another video;
roughly 1 in 4 to the offer.

## Step 8 — Add production notes

Mark inline throughout the script:

- `[B-ROLL: description]` — screen recordings, graphics, demos.
- `[TEXT ON SCREEN: text]` — key stats, steps, important quotes.
- `[EMPHASIS]` — words/phrases to stress in delivery.
- `[PAUSE]` — dramatic pause after a key reveal.
- `[ENERGY UP]` / `[ENERGY DOWN]` — pacing changes.

## Step 9 — Quality check

Before delivering, verify every item:

- Hook addresses the viewer's pain directly; sentence one matches the title.
- Clear, specific value promise inside the first 30 seconds.
- Foundation/story intro present before any teaching.
- Smooth transitions; one loop closes as the next opens.
- Examples are specific and proof is named — no vague claims.
- Conversational language — "use" not "utilize", "method" not "methodology".
- Point ordering: 2nd-best first, best second.
- Rehooks present every 2–3 minutes.
- No wrap-up language before the CTA; sign-off is exact.
- Emotional journey arc is complete.
- Reads naturally aloud; matches Jeaviit's calm, young, direct, no-hype voice.

## Voice

Calm, young, clear, no-nonsense teacher — very similar to Michele Torti.
Confident but not arrogant. No hype, no fake urgency, no shouting. Explain *why*
before *what*. Authority comes from clarity, specificity, and named proof.

---

## Output

Save the script as a Markdown file to:
`C:\Users\LENOVO\OneDrive\Desktop\JEAVIIT BHAAT\Outputs\Youtube\youtube-scripts\`
Name the file after the video topic/title (kebab-case, e.g.
`how-to-land-your-first-ai-client.md`).

Use this exact template at the top of the file:

```markdown
# [Video Title]

**Target Length**: X minutes (~Y words)
**Hook Style**: [Question/Shocking/Story/Preview]
**Audience**: [aspiring agency owners / high-ticket local business]
**Emotional Journey**: [Start emotion] -> [Middle] -> [End emotion]

---

[Full script with timestamped section headers and inline production notes]
```

Use timestamped section headers (e.g. `## Hook (0:00–0:35)`,
`## Section 1: ... (0:35–3:30)`) so the script doubles as a shot plan. After
saving, give Jeaviit a clickable markdown link to the file and a 2–3 line
summary of the script's angle and structure.
