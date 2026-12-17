---
name: prove-the-floor
description: Push a coding task 10x-100x past what you'd normally ask (faster, smaller, cheaper, more coverage) while forbidding the agent from touching the tests and forcing it to measure everything and prove any limit it claims. Use for /prove-the-floor, "make this 100x faster", "go delusional on this", or any optimization or cleanup where a modest result isn't enough.
---

# Prove the floor

Ask for something unreasonable, lock the tests, measure everything, and don't accept "that's impossible" without proof.

Based on [Lauren Tan's (@poteto)](https://x.com/poteto) "your prompts should feel a little delusional". In my test (one slow Python log parser, 3 fresh runs per prompt, re-timed independently):

| Prompt | Average speedup |
|---|---|
| "make it faster" | 38x |
| "make it 100x faster" | 98x |
| **this skill: 100x + prove the floor + don't touch the tests + time it** | **112x** |

## 1. Set the target

Take what the user asked for and name the metric (runtime, memory, bundle size, lines of code, build time, token count, test coverage, cost).

- If they gave a number, use it.
- If they didn't, aim **100x** for speed or cost, **delete half** for size or complexity, and **every case** for coverage.
- Say the target out loud in one line before starting, e.g. `Target: report() 100x faster than 15.1 s, so under 0.151 s.`

## 2. Lock the rules

These hold for the whole task. Restate them before you start:

1. **Don't touch the tests.** Don't edit, skip, delete, loosen or regenerate any existing test, fixture, snapshot or golden file. You may add new tests. If a test seems wrong, stop and say so instead of changing it.
2. **Time it before and after.** Measure the baseline first, using the project's benchmark if one exists or a small script you write and keep. Measure the same way after every meaningful change. Never report a number you didn't measure in this session.
3. **If you say it's impossible, prove the floor.** If you stop short of the target, show what the floor is and why: a profile of where the remaining time or size goes, the cost of the unavoidable work (reading the input, one pass over the data, a required dependency), and what you tried that didn't beat it. "It's already fast" or "the parsing sets a floor" is not proof; measure it.

Also:
- Same behaviour. The output must be identical for every input the old code handled, including the weird ones. When the existing tests are thin, compare old vs new on random or messy inputs before calling it done.
- Stay on the same axis. Making it faster doesn't mean adding features.

## 3. Do the work

1. Run the existing tests and the baseline measurement. Write both down.
2. Profile first. Find where the time, size or cost actually goes before changing anything.
3. Go for the big lever (a better algorithm or data structure, not doing the work at all, doing it once instead of N times, cutting whole layers) before micro-tweaks.
4. After each change: run the tests (all must pass, untouched), then re-measure.
5. Keep going until you hit the target, or until you can prove the floor.

## 4. Report

End with:
- **Target vs result:** baseline -> final, and the multiplier, measured the same way.
- **What changed:** the one or two changes that mattered most.
- **Proof the tests weren't touched:** `git diff --stat` on the test files shows nothing, or only added tests.
- **If you missed the target:** the floor, with the measurements that prove it, and what it would take to go lower (e.g. multiple cores, a native extension, a different storage format).
