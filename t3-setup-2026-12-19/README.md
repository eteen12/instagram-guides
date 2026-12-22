# The T3 Code setup: one agent plans, the others build

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 19, 2026

One agent writing everything is how you get slop. Here's the setup instead:

1. **You** describe what you want.
2. **Astra** (the orchestrator) plans it and hands out the work. It isn't allowed to write code.
3. **Opus** agents each build one small piece, test it, and open a pull request.
4. **Two Fable reviewers** check every pull request for bugs and security holes before it merges.

[T3 Code](https://github.com/pingdotgg/t3code) is the free, open source app that runs Codex and Claude Code in one place, so Astra can hand work to Opus.

## 1. Download T3 Code

Get it from [t3.codes/download](https://t3.codes/download), or:

| | |
| --- | --- |
| Mac | `brew install --cask t3-code` |
| Windows | `winget install T3Tools.T3Code` |
| Linux | `.deb` or AppImage from [t3.codes/download](https://t3.codes/download) |

You also need [git](https://git-scm.com/downloads), the [GitHub CLI](https://cli.github.com), and your project in a GitHub repo. Run `gh auth login` once.

## 2. Connect your subscriptions

T3 Code uses the plans you already pay for. Open **Settings → Providers** and turn on:

- **Codex** (your ChatGPT plan). If it isn't signed in, run `codex login`.
- **Claude** (your Claude plan). If it isn't signed in, run `claude auth login`.
- Anything else you have, like Grok Build or OpenCode.

## 3. Add the four skills

A skill is a set of instructions your agent follows.

| Skill | What it does |
| --- | --- |
| [`create-project`](skills/create-project/SKILL.md) | Turns your idea into small GitHub issues, one per piece of work |
| [`init`](skills/init/SKILL.md) | Makes an agent the orchestrator: it plans, hands out issues and reviews, but never codes |
| [`open-issue`](skills/open-issue/SKILL.md) | How a builder agent starts an issue: read everything, post a plan, then code |
| [`close-issue`](skills/close-issue/SKILL.md) | How a builder agent finishes: test, open a PR, write down what it did |

On Mac or Linux, this adds them to both Claude Code and Codex. It replaces any skills you already have with the same names.

```bash
git clone --depth 1 https://github.com/eteen12/instagram-guides /tmp/ig-guides
mkdir -p ~/.claude/skills ~/.agents/skills
cp -R /tmp/ig-guides/t3-setup-2026-12-19/skills/* ~/.claude/skills/
cp -R /tmp/ig-guides/t3-setup-2026-12-19/skills/* ~/.agents/skills/
```

On Windows, copy the four folders inside `skills` into `.claude\skills` and `.agents\skills` in your user folder.

**Then make them yours.** Tell your agent:

> In the init, open-issue, close-issue and create-project skills in ~/.claude/skills and ~/.agents/skills, replace "[your name]" with my name.

## 4. Add the two reviewers

Do this once per repo. You need to be an admin of it.

1. Install the [Claude GitHub app](https://github.com/apps/claude) on the repo.
2. Run `claude setup-token` and copy the token it gives you.
3. On GitHub, go to **Settings → Secrets and variables → Actions** and add it as `CLAUDE_CODE_OAUTH_TOKEN`. Never paste it in a chat or a file.
4. Copy [`ci/claude-review.yml`](ci/claude-review.yml) into your repo at `.github/workflows/claude-review.yml` and merge it into your main branch.

Both prompts are inside that file: `claude-review` looks for bugs, and `security-review` looks for security holes. A serious finding fails the check.

To block merging until both pass, go to **Settings → Rules → Rulesets**, make a rule for your main branch, and require `claude-review` and `security-review`.

The reviews use your Claude plan's limits. If your plan doesn't have Fable, change `claude-fable-5-2` in the file to a model you do have.

## 5. Connect Mobbin

[Mobbin](https://mobbin.com) is a library of 600,000+ screens from real apps. Connect it and your agents can look at real designs before they build your UI, instead of making it up. It needs a paid Mobbin plan.

**Claude Code:**

```bash
claude plugin marketplace add mobbin/skills
claude plugin install mobbin@mobbin
```

Start a new session, type `/mcp`, pick **plugin:mobbin:mobbin**, choose **Authenticate** and sign in to Mobbin.

**Codex:**

```bash
codex plugin marketplace add mobbin/skills
codex plugin add mobbin@mobbin
codex mcp login mobbin
```

Then when you ask for a screen, say:

> Search Mobbin for [onboarding screens from banking apps]. Show me the best three, then build ours from the one I pick.

Using something else? [Mobbin's setup docs](https://docs.mobbin.com/mcp/introduction) cover Cursor and more.

## 6. Run it

**Plan it.** Start a thread in T3 Code on your project, pick Astra 6.3, and type:

> $create-project I want to build [describe it like you're telling a friend]. Ask me anything you're unsure about.

It shows you the whole plan first. Nothing goes on GitHub until you say yes.

**Build it.** Start a new Astra thread:

> $init Start on issue #[number]. Use Opus subagents for the building.

It explains what it's about to do and waits for your OK. Then Opus builds it, the reviewers check it, and Astra sends back anything that isn't good enough. When everything passes, **Astra can merge the pull request itself**. To keep that for yourself, add "don't merge without asking me".

**Keep going.** It asks before each new issue. Once you trust it:

> Keep going through every issue under #[number] without asking me each time.

## Good to know

- Type `$init`, not `/init`. `/init` is a different built-in command.
- The skills label issues as Product, Feature, Component and Task. Custom issue types need a GitHub organization, so on a personal repo add "use labels instead of issue types".
- Commits go under your name, with no "made by AI" line. If you want one, delete that rule from `init`.
- Start with one small issue and watch it all the way through before you let it run.
- Pairs well with my [FUNCTIONS.md skill](../functions-md-2026-12-19/), which stops agents writing the same code twice.

Something broken or unclear? [Open an issue](https://github.com/eteen12/instagram-guides/issues).
