/**
 * fetch-channel-comments.ts
 * Fetches comments from the 5 most recent videos on a YouTube channel.
 * Uses YouTube Data API v3.
 *
 * Usage:
 *   npx tsx integrations/youtube/fetch-channel-comments.ts <channelId|@handle|channelUrl>
 *
 * Accepts:
 *   - Channel ID:  UCxxxxxxxxxxxxxxxxxxxxxx
 *   - Handle:      @jeaviitbhaat
 *   - Channel URL: https://www.youtube.com/@jeaviitbhaat
 *
 * Returns structured JSON to stdout.
 */

import fs from "fs";
import path from "path";

const VIDEOS_TO_FETCH = 5;
const VIDEOS_TO_SCAN = 15; // fetch extra to account for Shorts being filtered out
const COMMENTS_PER_VIDEO = 50;
const YT_BASE = "https://www.googleapis.com/youtube/v3";

// ── Env loader ────────────────────────────────────────────────────────────────

function loadEnv(): Record<string, string> {
  const envPath = path.resolve(__dirname, "../../.env");
  const lines = fs.readFileSync(envPath, "utf-8").split("\n");
  const env: Record<string, string> = {};
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const [key, ...rest] = trimmed.split("=");
    env[key.trim()] = rest.join("=").trim();
  }
  return env;
}

// ── Helpers ───────────────────────────────────────────────────────────────────

function parseChannelInput(input: string): { type: "id" | "handle"; value: string } {
  // Full URL — extract handle or channel ID
  const handleMatch = input.match(/youtube\.com\/@([\w.-]+)/);
  if (handleMatch) return { type: "handle", value: `@${handleMatch[1]}` };

  const idMatch = input.match(/youtube\.com\/channel\/(UC[\w-]+)/);
  if (idMatch) return { type: "id", value: idMatch[1] };

  // Bare @handle
  if (input.startsWith("@")) return { type: "handle", value: input };

  // Assume bare channel ID
  return { type: "id", value: input };
}

async function ytGet(endpoint: string, params: Record<string, string>): Promise<any> {
  const url = new URL(`${YT_BASE}/${endpoint}`);
  for (const [k, v] of Object.entries(params)) url.searchParams.set(k, v);

  const res = await fetch(url.toString());
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`YouTube API ${endpoint} failed (${res.status}): ${body}`);
  }
  return res.json();
}

// ── Core logic ────────────────────────────────────────────────────────────────

async function resolveChannelId(input: string, apiKey: string): Promise<string> {
  const parsed = parseChannelInput(input);

  const params: Record<string, string> = {
    part: "contentDetails",
    key: apiKey,
    maxResults: "1",
  };

  if (parsed.type === "handle") {
    params.forHandle = parsed.value;
  } else {
    params.id = parsed.value;
  }

  const data = await ytGet("channels", params);

  if (!data.items || data.items.length === 0) {
    throw new Error(`Channel not found for input: "${input}"`);
  }

  return data.items[0].id;
}

async function getUploadsPlaylistId(channelId: string, apiKey: string): Promise<string> {
  const data = await ytGet("channels", {
    part: "contentDetails",
    id: channelId,
    key: apiKey,
  });

  const playlistId = data.items?.[0]?.contentDetails?.relatedPlaylists?.uploads;
  if (!playlistId) throw new Error(`Could not find uploads playlist for channel: ${channelId}`);
  return playlistId;
}

function parseIsoDuration(iso: string): number {
  const m = iso.match(/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/);
  if (!m) return 0;
  return (parseInt(m[1] || "0") * 3600) + (parseInt(m[2] || "0") * 60) + parseInt(m[3] || "0");
}

async function getRecentVideos(
  playlistId: string,
  apiKey: string
): Promise<Array<{ videoId: string; title: string; publishedAt: string }>> {
  const playlistData = await ytGet("playlistItems", {
    part: "snippet",
    playlistId,
    maxResults: String(VIDEOS_TO_SCAN),
    key: apiKey,
  });

  const candidates = (playlistData.items || []).map((item: any) => ({
    videoId: item.snippet.resourceId.videoId,
    title: item.snippet.title,
    publishedAt: item.snippet.publishedAt,
  }));

  if (candidates.length === 0) return [];

  // Fetch durations for all candidates in one API call
  const ids = candidates.map((v: any) => v.videoId).join(",");
  const videoData = await ytGet("videos", {
    part: "contentDetails",
    id: ids,
    key: apiKey,
  });

  const durationMap: Record<string, number> = {};
  for (const item of (videoData.items || [])) {
    durationMap[item.id] = parseIsoDuration(item.contentDetails.duration);
  }

  const longForm = candidates.filter((v: any) => (durationMap[v.videoId] ?? 0) >= 300);

  if (longForm.length < VIDEOS_TO_FETCH) {
    console.error(`[fetch-channel-comments] Warning: only ${longForm.length} long-form videos found (≥5 min) after filtering ${candidates.length} candidates`);
  }

  return longForm.slice(0, VIDEOS_TO_FETCH);
}

async function getComments(
  videoId: string,
  apiKey: string
): Promise<Array<{ author: string; text: string; likeCount: number; publishedAt: string; replyCount: number }>> {
  try {
    const data = await ytGet("commentThreads", {
      part: "snippet",
      videoId,
      maxResults: String(COMMENTS_PER_VIDEO),
      order: "relevance",
      key: apiKey,
    });

    return (data.items || []).map((item: any) => {
      const c = item.snippet.topLevelComment.snippet;
      return {
        author: c.authorDisplayName,
        text: c.textDisplay,
        likeCount: c.likeCount,
        publishedAt: c.publishedAt,
        replyCount: item.snippet.totalReplyCount,
      };
    });
  } catch (err: any) {
    // Comments disabled on the video
    if (err.message.includes("disabled comments") || err.message.includes("403")) {
      return [];
    }
    throw err;
  }
}

// ── Main ──────────────────────────────────────────────────────────────────────

async function main() {
  const input = process.argv[2];
  if (!input) {
    console.error("Usage: npx tsx integrations/youtube/fetch-channel-comments.ts <channelId|@handle|channelUrl>");
    process.exit(1);
  }

  const env = loadEnv();
  const apiKey = env.YOUTUBE_API_KEY;
  if (!apiKey) {
    console.error("ERROR: YOUTUBE_API_KEY not found in .env");
    process.exit(1);
  }

  console.error(`[fetch-channel-comments] Resolving channel: ${input}`);
  const channelId = await resolveChannelId(input, apiKey);
  console.error(`[fetch-channel-comments] Channel ID: ${channelId}`);

  const uploadsPlaylistId = await getUploadsPlaylistId(channelId, apiKey);
  console.error(`[fetch-channel-comments] Uploads playlist: ${uploadsPlaylistId}`);

  const videos = await getRecentVideos(uploadsPlaylistId, apiKey);
  console.error(`[fetch-channel-comments] Found ${videos.length} recent videos`);

  const results = [];

  for (const video of videos) {
    console.error(`[fetch-channel-comments] Fetching comments for: "${video.title}"`);
    const comments = await getComments(video.videoId, apiKey);
    results.push({
      videoId: video.videoId,
      title: video.title,
      publishedAt: video.publishedAt,
      url: `https://www.youtube.com/watch?v=${video.videoId}`,
      commentCount: comments.length,
      comments,
    });
  }

  const output = {
    fetchedAt: new Date().toISOString(),
    channelId,
    videosFetched: results.length,
    videos: results,
  };

  console.log(JSON.stringify(output, null, 2));
}

main().catch((err) => {
  console.error(`[fetch-channel-comments] FATAL: ${err.message}`);
  process.exit(1);
});
