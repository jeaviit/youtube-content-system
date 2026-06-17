# Comment Analysis Report — Format Reference

This is the exact structure the markdown report must follow. The PDF generator
(`scripts/generate_pdf.py`) parses this structure, so keep the markup consistent:
`#`/`##`/`###` headings, `>` blockquotes for comment quotes, `|` tables,
`1.`/`-` lists, and `**bold**` inline.

---

## 1. Header

```markdown
# YouTube Comment Analysis Report

**Generated:** YYYY-MM-DD
**Channels analyzed:** N | **Videos analyzed:** N | **Comments analyzed:** N

One-paragraph executive summary: the single biggest content opportunity that
came out of this batch of comments, stated plainly.
```

---

## 2. Per-Channel Sections

One `##` section per channel. Jeaviit's own channel first (once it exists),
then competitors in the order they were fetched.

```markdown
## @handle (Display Name)

**N subscribers | 5 videos | N comments fetched | N relevant comments**

Optional 1-2 sentence intro on what this channel's audience keeps asking for —
the pattern, not a list.

### Top 4 Content Ideas Requested by This Audience

1. **Idea Title (Descriptive Subtitle)**
   One short paragraph explaining why this is requested and what video angle it
   maps to for Jeaviit's channel.
   > "Exact comment quote text here" — @username (N likes)
   > "Another supporting quote" — @username2 (N likes)

2. **Second Idea Title (Subtitle)**
   Context paragraph.
   > "Quote" — @author (N likes)

3. **Third Idea Title (Subtitle)**
   Context paragraph.
   > "Quote" — @author (N likes)

4. **Fourth Idea Title (Subtitle)**
   Context paragraph.
   > "Quote" — @author (N likes)
```

Rules:
- Always exactly 4 ideas per channel, ranked most to least requested.
- Every idea is backed by at least one real comment quote with its like count.
- Quotes are verbatim from the fetched JSON — never paraphrased or invented.
- If a channel has fewer than 4 clear idea clusters, surface the strongest 4
  signals available and say so in the intro line rather than padding.

---

## 3. Cross-Channel Section

```markdown
## Cross-Channel Themes

### Common Requests Across All Channels

1. **"Theme Title"** (Channel1, Channel2, Channel3)
   Analysis paragraph: what the shared demand signal is and why it matters.

2. **"Second Theme"** (Channel1, Channel2)
   Analysis paragraph.

### Underserved Topics

Bullet list of topics the audience asks about that none of these channels
cover well — the gaps.
- **Topic** — why it's underserved and the opening it creates.

### Content Opportunities Specific to Jeaviit (@handle)

1. **Opportunity Title** — description of the opportunity and why Jeaviit is
   well-positioned to own it (ties back to voice AI / AI agency positioning).
2. **Second Opportunity** — description.
```

---

## 4. Raw Statistics Table

```markdown
## Raw Statistics

| Channel | Subscribers | Videos | Comments Fetched | Relevant Comments | Avg Comments/Video |
|---|---|---|---|---|---|
| @handle1 | 12,300 | 5 | 248 | 41 | 49.6 |
| @handle2 | 8,900 | 5 | 250 | 33 | 50.0 |
| **Total** | — | 25 | 996 | 148 | 49.8 |
```

Notes:
- Use `—` for any value that genuinely cannot be pulled (e.g. hidden subscriber
  counts). Never guess a number.
- The final row is a bold **Total** summarizing the columns where a total makes
  sense.
