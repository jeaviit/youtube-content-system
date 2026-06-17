# YouTube Content System

End-to-end content pipeline for a YouTube channel — from raw idea to research, script, titles, and audience analysis.

## Components

### Script Writer (`youtube-script-writer/`)
Writes complete retention-optimised long-form YouTube scripts.
- Hook (first 30s), open loops, story intro, body with rehooks, CTA
- Inline production notes (b-roll cues, energy markers, text on screen)
- Targets 6th-grade reading level, active voice, specific proof points
- Based on analysis of top-performing AI agency creators

### Title Generator (`youtube-title-generator/`)
Generates 20 ranked YouTube titles from a video description.
- Each title scored on Curiosity, Specificity, and Emotion (5 pts each, /15 total)
- Ranked table output with scores and reasoning

### Comment Analysis (`comment-analysis-report/`)
Scrapes YouTube comments from competitor channels and extracts:
- Recurring audience pain points
- Content ideas your audience is asking for
- Sentiment patterns and engagement hooks
- Exports to markdown report + PDF

### Scripts
| File | Purpose |
|---|---|
| `scripts/youtube-transcript.ts` | Fetch video transcripts without an API key |
| `scripts/fetch-channel-comments.ts` | Pull comments from any channel's videos |

## Setup

```bash
npm install
```

Required in `.env`:
```
YOUTUBE_API_KEY=your_youtube_data_api_v3_key
```

---

Built by [Jeaviit Bhaat](https://linkedin.com/in/jeaviit-bhaat) — Founder, GrowthOS
