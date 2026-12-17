# The delusional prompt that got me 112x

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 17, 2026

## What happened

[Lauren Tan (@poteto)](https://x.com/poteto) posted that your prompts should feel a little delusional ("make this 100x faster"). I tested it. I gave Claude Code one slow Python function (15 seconds to parse 200,000 log lines) four different ways, three runs each, a fresh agent every time, and then re-timed every result myself:

| Prompt | Average speedup |
|---|---|
| A: "make it faster" | 38x |
| B: "make it 100 times faster" | 98x |
| **C: 100x, but if it's impossible prove it, don't touch the tests, time everything** | **112x** |
| D: the be-delusional skill | 110x |

Prompt C won and cost less than D. Every version still passed the original tests. One more thing: the agents over-reported their own speedups (some claimed 200x and measured 100x), so always time it yourself.

## The exact prompt

Paste this into Claude Code and swap in your own function and number:

```
Make report() in analyze.py 100x faster.

1. If it's impossible, prove the floor. Tell me the fastest you got and why that's the floor.
2. Don't touch the tests. Don't edit, skip or delete any test.
3. Time it before and after. Time it with bench.py.
```

## As a skill

[`prove-the-floor/SKILL.md`](prove-the-floor/SKILL.md) is the same idea for any task, not just speed: it sets a 10x-100x target, locks the tests, measures before and after, and makes the agent prove any limit it hits.

Install it for Claude Code:

```bash
mkdir -p ~/.claude/skills/prove-the-floor
curl -fsSL https://raw.githubusercontent.com/eteen12/instagram-guides/main/delusional-prompt-2026-12-17/prove-the-floor/SKILL.md \
  -o ~/.claude/skills/prove-the-floor/SKILL.md
```

Then say `/prove-the-floor make the build 10x faster`, or just "go delusional on this function".

Or hand it to your agent: "install the skill at https://github.com/eteen12/instagram-guides/tree/main/delusional-prompt-2026-12-17/prove-the-floor".
