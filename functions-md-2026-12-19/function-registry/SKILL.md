---
name: function-registry
description: Keep a FUNCTIONS.md registry of every function, class method and component other files can call, and make the agent check it before writing anything new so it reuses instead of duplicating. Use for /function-registry, "set up FUNCTIONS.md", "stop the agent rewriting functions", before writing any new function in a repo that has a FUNCTIONS.md, and whenever a change adds, renames, moves or deletes a callable function.
---

# Function registry (FUNCTIONS.md)

Agents start every session with zero memory of your codebase, so they happily write a fifth `formatPrice()` next to the four you already have. This skill fixes that with one file at the repo root, `FUNCTIONS.md`, that lists every function another file can call, and one rule: **check it before you write, reuse if it exists, update it in the same change.**

## 1. Before writing any new function

1. Open `FUNCTIONS.md` and search it for the job you're about to do (by name, by what it does, by the data it touches).
2. Also search the code (`grep`/`rg` for likely names) in case the registry is behind.
3. If something already does the job: **reuse it**, or extend it (a new optional parameter, a small generalisation). Don't write a near-copy.
4. Only if nothing fits: write the new function, test it, then add its entry.

Say what you found in one line before coding, e.g. `Registry: formatPrice() in src/lib/money.ts already does this, reusing it.`

## 2. The format

Entries are grouped under `## <folder or module>` headings, alphabetical within each group:

```markdown
## src/lib

### `formatPrice(cents: number, currency?: string): string`
- Location: `src/lib/money.ts`
- Does: Turns an amount in cents into a display string like `$12.50`.
- Used in:
  - `src/components/CartRow.tsx`
  - `src/app/checkout/page.tsx`
```

- **What goes in:** exported functions, public class methods and components, anything another file can call. File-private helpers stay out.
- **Signature:** the real one, with parameter and return types.
- **Does:** one or two sentences on what it does. Nothing else: no history, no "works well", no who asked for it.
- **Used in:** every non-test file that calls it, as paths without line numbers.

## 3. Keep it true in the same change

Every change that adds, changes, moves or deletes a callable function updates `FUNCTIONS.md` in the same commit or PR:

- New function → add its entry.
- Signature, location or behaviour changed → update the entry.
- Deleted → remove the entry.
- A call added or removed somewhere → add or remove that file under "Used in".

A stale registry is worse than none, because agents trust it.

## 4. No FUNCTIONS.md yet?

Create it and document only the functions your change adds or touches. Backfilling the whole repo is its own task; offer it, don't do it unasked. When asked to backfill, go folder by folder and finish one group before starting the next.

## 5. Make it stick (optional but recommended)

Put the rule where every agent reads it, so it survives fresh sessions:

```markdown
# Function registry
Before writing a new function, read FUNCTIONS.md and search the code for one that already does the job. Reuse or extend it. Only if none exists: write it, test it, then add its entry. Every change that adds, changes, moves or deletes a callable function updates FUNCTIONS.md in the same change.
```

Add that block to your `CLAUDE.md` / `AGENTS.md`. If you have an AI code reviewer in CI, give it the same rule so it flags PRs that add a function without a registry entry.
