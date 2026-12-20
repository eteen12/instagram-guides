# The planning skill that stops your agents asking you questions

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 20, 2026

## The problem

Your agents keep stopping because you're too vague. An agent is only as good as the context you give it. Hand it one big idea and it hits a decision every few minutes, so it either guesses (that's the slop) or stops and asks you.

## The fix

Break the idea down before any agent writes code:

1. **Product → Feature → Component → Task.** Every project becomes a tree of GitHub issues, and tasks can hold subtasks.
2. **One task = one tiny piece of logic = one PR.** Agents do way better building one thing than changing a bunch of things across a ton of files.
3. **Every decision goes into the issue.** The values, examples and "don't do this" from your chat are written into the task, so a fresh agent can pick it up cold.
4. **Anything unclear gets asked before it starts.** Nothing gets filed as a guess. If the agent would have to guess, it asks you while you're still at your desk, not halfway through the build.

Then your agents walk the tree top to bottom, one task at a time.

## The skill

[`create-project/`](create-project/) teaches your agent the whole routine: how to split the tree, what goes in each issue, the blockers, and an approval step so nothing hits GitHub until you've seen the draft.

Install it for Claude Code:

```bash
mkdir -p ~/.claude/skills/create-project/references
BASE=https://raw.githubusercontent.com/eteen12/instagram-guides/main/create-project-2026-12-20/create-project
curl -fsSL $BASE/SKILL.md -o ~/.claude/skills/create-project/SKILL.md
curl -fsSL $BASE/references/issue-formats.md -o ~/.claude/skills/create-project/references/issue-formats.md
```

Replace `[your name]` in `SKILL.md` with your name, so the agent knows who makes the decisions.

Then say `/create-project` and paste your idea, spec or meeting notes.

Or hand it to your agent: "install the skill at https://github.com/eteen12/instagram-guides/tree/main/create-project-2026-12-20/create-project".

## Want agents to build the tree too?

This skill only plans. The skills that work through the issues one by one (`init`, `open-issue`, `close-issue`) are in the [T3 Code setup guide](../t3-setup-2026-12-19/).
