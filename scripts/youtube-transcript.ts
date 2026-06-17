/**
 * youtube-transcript.ts
 * Fetches transcript + timestamps for any YouTube video.
 * No API key required — pulls from YouTube's public caption data.
 *
 * Usage:
 *   npx tsx integrations/youtube-transcript.ts <videoId|videoUrl>
 *
 * Returns structured JSON to stdout:
 *   { videoId, transcript: [{ text, start, duration }], fullText }
 */

import { YoutubeTranscript } from "youtube-transcript";

async function getTranscript(input: string) {
  // Accept full URL or bare video ID
  let videoId = input;
  const urlMatch = input.match(
    /(?:youtube\.com\/watch\?v=|youtu\.be\/)([a-zA-Z0-9_-]{11})/
  );
  if (urlMatch) {
    videoId = urlMatch[1];
  }

  console.error(`[youtube-transcript] Fetching transcript for: ${videoId}`);

  try {
    const transcript = await YoutubeTranscript.fetchTranscript(videoId);

    if (!transcript || transcript.length === 0) {
      console.error(`[youtube-transcript] ERROR: No transcript found for ${videoId}`);
      process.exit(1);
    }

    const fullText = transcript.map((t) => t.text).join(" ");

    const result = {
      videoId,
      transcript: transcript.map((t) => ({
        text: t.text,
        start: Math.round(t.offset / 1000), // convert ms to seconds
        duration: Math.round(t.duration / 1000),
      })),
      fullText,
    };

    console.log(JSON.stringify(result, null, 2));
  } catch (err: any) {
    console.error(`[youtube-transcript] ERROR: ${err.message}`);
    process.exit(1);
  }
}

const input = process.argv[2];
if (!input) {
  console.error("Usage: npx tsx integrations/youtube-transcript.ts <videoId|videoUrl>");
  process.exit(1);
}

getTranscript(input);
