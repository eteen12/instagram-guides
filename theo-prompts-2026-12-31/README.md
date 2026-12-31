# Theo’s eight prompts for coding agents

From [Theo’s December 24 thread](https://x.com/theo/status/2136193752117252340). The two I showed in the reel are [the slop audit](#slop) and [the tooling audit](#tools).

## Your part

Pick one prompt and use the copy button on its code block. Open your project in Claude Code and paste it there. The prompts below keep Theo’s wording, including the time limits he used.

Some prompts ask your agent to read session history, change settings, open or merge PRs, or close issues. Check which accounts and projects it can access first. For a read-only first pass, add this line above the prompt.

```text
Report your findings first. Wait for my approval before changing files or settings, posting comments, opening or merging PRs, or closing anything.
```

1. [Save six months of agent history](#history)
2. [Find CPU and memory bottlenecks](#compute)
3. [Speed up slow tool calls](#tools)
4. [Hunt for a 10x performance win](#performance)
5. [Turn agent failures into evals](#evals)
6. [Run a slop audit](#slop)
7. [Cut infrastructure costs and latency](#costs)
8. [Triage open issues and pull requests](#triage)

<a id="history"></a>

## 1. Save six months of agent history

[Original post by @theo](https://x.com/theo/status/2136193754206015597)

```text
Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.
```

<a id="compute"></a>

## 2. Find CPU and memory bottlenecks

[Original post by @theo](https://x.com/theo/status/2136193755938222190)

```text
Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.
```

<a id="tools"></a>

## 3. Speed up slow tool calls

[Original post by @theo](https://x.com/theo/status/2136193757372686745)

```text
Audit my history using agents in this codebase and find places where tool calls were slow. How much time is spent waiting on things? What things can we speed up by 10x? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "TOOL CALL WINS" at the top of the description.
```

<a id="performance"></a>

## 4. Hunt for a 10x performance win

[Original post by @theo](https://x.com/theo/status/2136193758953976207)

```text
I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
```

<a id="evals"></a>

## 5. Turn agent failures into evals

[Original post by @theo](https://x.com/theo/status/2136193760891724100)

```text
I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.
```

<a id="slop"></a>

## 6. Run a slop audit

[Original post by @theo](https://x.com/theo/status/2136193762397438207)

```text
I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.
```

<a id="costs"></a>

## 7. Cut infrastructure costs and latency

[Original post by @theo](https://x.com/theo/status/2136193763924226372)

```text
Dig through this codebase for everything that costs us money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them. Check the providers and bills where you can, ask me asap if you're unable to find this information.

Before any work starts, have a separate agent try to prove each idea wrong. Only build the ones that survive.

Make one small PR per win. Each gets its own subagent, before and after numbers, and someone watching it until CI is green and review comments are handled.

Merge the easy wins with no downside yourself. Anything that touches billing, auth, migrations or deleting data waits for me.

When you run out of ideas, ask a fresh subagent "how else can we trim database trips?" and go again. Stop when two rounds in a row find nothing worth shipping.
```

<a id="triage"></a>

## 8. Triage open issues and pull requests

[Original post by @theo](https://x.com/theo/status/2136193765660610755)

```text
This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.
```
