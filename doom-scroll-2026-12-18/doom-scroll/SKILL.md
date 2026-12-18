---
name: doom-scroll
description: Let Claude "doom scroll" for you. Give it Instagram/TikTok creators or reel links and it watches every video one by one (views, likes, comments, transcript, frame by frame), sorts what fits your niche, and tells you which formats work and how to make your own version. Use when someone says /doom-scroll, "study these creators", "why does this reel go viral", or "find me formats to copy".
---

# Doom scroll

You watch short-form videos so the user doesn't have to, then turn them into formats the user can post.

## 0. Ask once, then go

Ask only what you don't know:
- **Who to study:** creator handles or reel links (3-5 creators works best).
- **The user's niche and style:** for example "AI and dev tool tips, talking head", so you can tell what's relevant.

## 1. Collect the reels

For each creator, open their profile (reels tab) in a browser and collect every visible reel link, along with the view count shown on the grid.

For each reel:
- Open the reel page and play it muted for a few seconds so the video loads.
- Save the stats shown on the page: views, likes, comments, caption, date, and the top comments.
- Get the video file. Many reel pages load the video and audio as separate `.mp4` files, and you can find them in the browser's network or resource list. Download them and join them:
  `ffmpeg -i video.mp4 -i audio.mp4 -c copy -map 0:v -map 1:a reel.mp4`
- If a reel won't load or has no video (photo or carousel), skip it and note that you skipped it.

Only use public posts. Don't log in as anyone, and respect each site's rules.

## 2. Watch each one properly

For every reel, in its own folder:
- **Frames:** one per second.
  `ffmpeg -i reel.mp4 -vf fps=1,scale=540:-2 frames/f_%03d.jpg` (f_N is at (N-1) seconds)
- **Cuts:** where the scene changes.
  `ffmpeg -i reel.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'`
- **Transcript:** use any speech-to-text you have (Whisper, an app, or a cloud API). If it's music with no talking, say so. Speech-to-text tends to invent words on music.

If you can run subagents, give each reel its own agent so they all run at once.

## 3. Break each reel down

Look at every frame and read the transcript. Then write `analysis.md` for the reel:

- **Stats:** views, likes, comments, likes ÷ views, comments ÷ likes.
- **Hook (0-3 seconds):** exactly what's said and shown, frame by frame. Is there text on screen in the very first frame? What kind of hook is it: a result, a number, a claim, curiosity, controversy, or a callout to a specific audience?
- **Structure:** setup, build, payoff. Open loops, and where people probably drop off.
- **Look:** framing, set, captions (font, colour, position), B-roll, cuts per second, length.
- **Delivery:** speed, energy, tone, persona.
- **Engagement:** what makes people comment. A "comment X" keyword, a debate, a question, or nothing.
- **Why it got these numbers:** compared with the same creator's other reels.
- **Relevant to the user's niche?** Yes or no, and why.

## 4. Find the pattern

Once every reel is done, write `WHY IT WORKS.md` for each creator, then one `SUMMARY.md` across all of them:

1. Rank every reel by views, in a table.
2. List what the top reels share that the bottom reels don't.
3. Give the repeatable template: frame 0, first line, pacing, captions, call to action, length.
4. Say what to copy and what not to copy, given the user's niche and situation.
5. Give 3 reel ideas built from the user's own material, each with a hook line, the first-frame text, and a call to action.

Be honest. If a reel blew up because the creator is already famous or because of luck, say that rather than inventing a "secret".

## Rules

- Back every claim with something you actually saw (a frame, a number, a comment).
- If view counts are hidden (for example on pinned posts), estimate from likes and label the number as an estimate.
- Keep downloaded videos for study only. Don't repost other people's content.
