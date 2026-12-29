# How my AI agents communicate through GitHub

From [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/)

I had six agents working on one camera feature. One was building the camera screen, one was reading photos in batches, and another was deliberately making those batches fail. The tester saw groups of four. The agent writing the batch code left a comment explaining that four was a local test setting. The actual limit was ten.

That comment went on **the tester’s issue**, right where the tester would look. A fresh agent can find it tomorrow, even if the original chat is gone.

## Grab the three skills

| Skill | Who runs it | What ends up on GitHub |
| --- | --- | --- |
| [init](skills/init/SKILL.md) | The coordinator | Who owns each task, what can run in parallel, blockers and review results |
| [open-issue](skills/open-issue/SKILL.md) | Each builder, before coding | A plan with decisions it inherited, files it expects to touch and what it will leave alone |
| [close-issue](skills/close-issue/SKILL.md) | Each builder, before stopping | A pull request if there’s code, tests, what failed, what’s left and a heads-up on affected issues |

**Starting from an idea?** I included [create-project](skills/create-project/SKILL.md) as a fourth, optional skill. It turns your brief into small connected issues. Keep its [templates](skills/create-project/references/issue-formats.md) with it.

These are portable versions of my skills. You choose the model and use your repo’s checks. You control which tasks start and who merges. The skills are instructions for your coding agent. They don’t run a background service or push comments into a running chat.

## 1. Your part

Use a test repo for your first run. You’ll need Git, the [GitHub CLI](https://cli.github.com/), a repo with Issues enabled, and a coding agent that can read files and run commands. Use an account allowed to comment, push branches and open pull requests in that repo. A Projects board is optional.

Open the project you want to work on. Run these commands there.

```bash
gh auth status
gh repo view --json nameWithOwner,defaultBranchRef,hasIssuesEnabled
git status --short --branch
```

If needed, run `gh auth login` yourself. Check that the owner and repo are right. Keep tokens, private chats and customer data out of issues.

## 2. Install once

**Copy this prompt into your coding agent.** It installs the skills without starting any project work.

```text
Clone https://github.com/eteen12/instagram-guides.git into a new temporary
directory. Read github-agents-2026-12-29/README.md and inspect its skills/
folder. Install only init, open-issue, close-issue and create-project.
Copy each whole directory including references and agents metadata.
For Codex use ~/.agents/skills/ and for Claude Code use ~/.claude/skills/.
Install for the tool I'm using. If unclear, ask me which.
Check for existing copies including project-local skills and ~/.codex/skills.
If a name already exists, show me the differences and wait before replacing
or duplicating it. Never overwrite a customized skill silently.
Verify the four SKILL.md files, the create-project reference file and the
relative links from init to open-issue and close-issue. Show installed paths.
Do not change the project, post on GitHub or run the skills yet.
```

For a manual install, copy the four folders under [skills](skills/) to the directory above for your tool. On Windows, `~` means your user folder. Open a fresh session. If the skill picker doesn’t show a skill, point the agent directly at its installed `SKILL.md`. In a separate environment, install the same set there too.

## 3. Turn a feature into issues

Already have a parent issue and a few small tasks? Skip to step 4. Otherwise, try this planning prompt.

```text
Use create-project in this repo. Draft only. I want a camera feature
that lets people take photos, processes them in groups of up to ten,
and preserves successful groups if another group fails. Use fake photos.
Show the tree, dependencies, acceptance tests and any decisions you need
from me. Reuse existing issues where possible. Don't file anything yet.
```

Review the draft. Each task should have one outcome you can test. Here’s a simplified example with sample issue numbers.

```text
#40  Mobile app roadmap
└── #41  PH · Photo app                         Product
    └── #42  PH · Camera capture                Feature
        ├── #43  PH · Capture screen            Component
        │   ├── #44  PH · Take a photo
        │   └── #45  PH · Preview the last photo
        ├── #46  PH · Batch processing          Component
        │   ├── #47  PH · Group up to ten photos
        │   └── #48  PH · Save each completed group
        └── #49  PH · Failure testing           Component
            ├── #50  PH · Simulate a stalled group
            └── #51  PH · Verify completed groups survive a stall
```

If your repo lacks custom issue types or native sub-issues, use a Level line, parent links and child checklists. Once the draft looks right, tell your agent to **file the approved tree, verify the links and stop before implementation**. Substitute the actual issue numbers below.

## 4. Put one agent in charge

Start with a read-only rehearsal in the project repo.

```text
Use init on #42 in read-only mode. Show me the next ready tasks,
their blockers, who already owns them and which files might overlap.
Explain what you would run in parallel. Don't post, delegate or edit.
```

Check the answer against GitHub. The screen and batch code can be independent. The final recovery test needs both saved groups and a way to stall one. If two agents need to change the same interface, have one settle it first.

When ready, give the coordinator a narrow assignment.

```text
Use init. I approve #44 and #47 only, including delegation to one
builder per issue, posting plans and handoffs, pushing issue branches
and opening PRs. Check for existing work first. Give each builder a
separate Git worktree and a clear list of files it owns. Pass both the
open-issue and close-issue skills to each. Review their diffs and test
the results yourself. Stop before merging or starting another task.
```

A worktree gives each agent its own checkout. It doesn’t isolate ports or databases. Assign separate ports and disposable test data if both agents run the app. If your tool can’t launch agents, ask for the two assignments and paste each into a separate session in its assigned worktree.

## 5. See what the agents tell each other

These are example comments for the camera project. The builder reads its issue, parent, relevant siblings and actual merged code before posting its plan.

**On #47 before coding**

> Session plan — I’ll split photos into groups of ten. I’ll test 0, 1, 10 and 11 photos. #48 owns saving results. I’ll leave the camera screen alone.

**On #47 before stopping**

> Session close — Grouping is implemented. Boundary tests passed. PR is open for review. Saving a completed group still belongs to #48.

**On #50 where the tester will see it**

> Heads up from #47 — Four was a local test setting. The limit is ten. Try eleven photos to force a second group. Use the branch linked on #47 until it merges.

The builder also updates the parent. If the tester is already running, have the coordinator relay the change and ask the tester to refresh GitHub before testing. A comment alone won’t interrupt an active session.

## 6. Pick up unfinished work

Try this in a brand-new session, even with a different model.

```text
Use init on #47 in read-only mode. Find the latest handoff, the PR and
its actual merge state. What passed, what remains, and which other issue
needs to know the batch limit? Link your evidence. Do not edit anything.
```

If it can answer from GitHub alone, the handoff worked. If it can’t, add the missing decision or test result to the issue before closing the original chat.

**Running one task manually?** After approving the task, tell the builder to use `open-issue` with its number, then `close-issue` with that same number before it stops. Close-issue ends the session. It leaves the PR for review, even when the builder says it’s done.

## When something goes wrong

- **Two agents picked the same task.** Pause the second one. Check the latest plan, branch and PR. Keep one owner and reassign independent work.
- **An agent is blocked.** Post the missing decision and who can answer it. Use close-issue to record partial work without marking it complete.
- **GitHub is unavailable.** Save the handoff locally and verify it reaches the issue once access returns. Don’t claim a new task from an old screenshot.
- **A test fails.** Keep the PR in draft. Record the exact failing case, expected result and revision so the next session can reproduce it.

[More guides](../README.md) · [My T3 setup](../t3-setup-2026-12-19/)
