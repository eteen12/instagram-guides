# The FUNCTIONS.md skill that stops agents writing the same code twice

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 19, 2026

## The problem

AI code isn't usually bad. The problem is that every agent starts with zero context, so it writes its own version of a function you already have. A few weeks later you've got four `formatPrice()` functions that do the same thing, and when one breaks the others don't.

## The fix

Every repo gets one file at the root, `FUNCTIONS.md`. It lists every function in the app: where it lives, what it does in one sentence, and every file that uses it. The rule is simple:

1. **Before writing anything new, check FUNCTIONS.md.**
2. **If it already exists, reuse it.**
3. **Every change that adds or changes a function updates the file in the same PR.**

Give your AI code reviewer the same rule and it becomes a hard rule: a PR that adds a function without an entry gets flagged.

An entry looks like this:

```markdown
### `formatPrice(cents: number, currency?: string): string`
- Location: `src/lib/money.ts`
- Does: Turns an amount in cents into a display string like `$12.50`.
- Used in:
  - `src/components/CartRow.tsx`
  - `src/app/checkout/page.tsx`
```

## The skill

[`function-registry/SKILL.md`](function-registry/SKILL.md) teaches Claude Code the whole routine: check before writing, the exact format, keeping it current, and what to do in a repo that doesn't have one yet.

Install it for Claude Code:

```bash
mkdir -p ~/.claude/skills/function-registry
curl -fsSL https://raw.githubusercontent.com/eteen12/instagram-guides/main/functions-md-2026-12-19/function-registry/SKILL.md \
  -o ~/.claude/skills/function-registry/SKILL.md
```

Then say `/function-registry set up FUNCTIONS.md for this repo`, or just start coding: the skill kicks in before the agent writes a new function.

Or hand it to your agent: "install the skill at https://github.com/eteen12/instagram-guides/tree/main/functions-md-2026-12-19/function-registry".

## Make it a rule for every session

Paste this into your `CLAUDE.md` (or `AGENTS.md`) so agents follow it even without the skill:

```markdown
# Function registry
Before writing a new function, read FUNCTIONS.md and search the code for one that already does the job. Reuse or extend it. Only if none exists: write it, test it, then add its entry. Every change that adds, changes, moves or deletes a callable function updates FUNCTIONS.md in the same change.
```
