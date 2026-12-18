# I gave Claude a doom scrolling addiction

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 18, 2026

## What it does

You give Claude a few creators you like. It goes through every reel one by one: views, likes, comments, the transcript, and every frame (editing, animations, how they talk, the hook). It sorts what fits your niche, finds what the viral ones have in common, and gives you reel ideas in your own style.

## The one thing it found

**The first 3 seconds are the most important part of every viral video.** The big ones show the result or the claim right away, in the very first frame, before any intro.

## Install

```bash
mkdir -p ~/.claude/skills/doom-scroll
curl -fsSL https://raw.githubusercontent.com/eteen12/instagram-guides/main/doom-scroll-2026-12-18/doom-scroll/SKILL.md \
  -o ~/.claude/skills/doom-scroll/SKILL.md
```

Then tell Claude Code: "doom scroll these creators" and paste a few profile links. It needs a browser it can drive and `ffmpeg`, plus any speech-to-text (Whisper works).
