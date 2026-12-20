# Issue formats

Adaptable content shapes, not mandatory boilerplate. Omit a section only when it would be empty. A leaf stays as short as its one outcome allows, but never thinner than the decisions that govern it.

Titles everywhere are `TAG · Plain name`. The GitHub issue type carries the level (Product, Feature, Component, Task). Never put the level, a number or the parent's name in the title.

## Single-purpose check

Before using a leaf format, state the leaf's outcome in one short sentence. It must describe exactly one specific piece of functionality (one rule, field, validation, screen state, endpoint, error case or bug fix), or one concrete unblocking artifact. Default to splitting.

Split the leaf when:

- The sentence joins separate actions with "and", "or", "plus", "with" or a comma list, or uses a broad verb like "handle", "support" or "manage".
- The title names an area (`Quote validation`) instead of one observable behaviour (`Reject quotes with a negative margin`).
- Either part could be merged, reverted, validated or handed off independently.
- A smaller piece of it would still be useful or testable on its own.
- It covers several variants or failure cases that each have their own behaviour.

Split by behaviour, never by file or layer.

Focused tests, required migrations, small documentation changes and configuration for that same outcome are part of the leaf, not separate things.

Parents are not executable bundles. Each parent has one shared outcome and coordinates the leaves beneath it.

## Root issue

```markdown
## Outcome
[What is true when the whole program is complete.]

## Product tags
| Tag | Product issue | Product |
|---|---|---|
| QP | #481 | Agent quoting platform |
| LR | #480 | Lead Review platform |

## Completion criteria
- [Observable program-level result]

## Scope and non-goals
[Boundaries and exclusions the user set.]

## Project-wide decisions
- [Decision, with the actual value or rule, and the reason given]
- Do not: [explicit user prohibition]

## Products in execution order
1. #481 — [One or two sentences]
2. #480 — [One or two sentences]

## Execution rule
Walk one leaf at a time. Start here, descend into each product, feature and component in listed order, and take the first leaf that is not done. If that leaf is blocked by another leaf in this tree, go implement the blocker first, then return and continue. If a blocker needs a human, its owner is named on the leaf. After a leaf completes, scan from the root again. Explicit blockers override list position.

## Human actions
- [Access, approval or decision, with its owner]
```

## Product or Feature epic

```markdown
## Outcome
[The shared result delivered by the children.]

## Children in execution order
1. #123 — [Purpose and boundary; current status]
2. #124 — [Purpose and boundary; current status]

## Dependencies and order
- #124 is blocked by #123 because [reason].

## Decisions that apply to everything below
- [Rule shared by the children, with values. Each affected child repeats the part it must obey.]
- Do not: [prohibition that applies across the children]

## Completion criteria
- [Combined result of the children]
```

## Component epic

Same shape as a Feature epic. When it is a hold:

```markdown
## Outcome
[What this component will deliver once the discussion happens.]

## Settled so far
- [Every decision already made that constrains this component, in full]

## Still to decide
- [Open question] — decided by [owner]

## Do not
- [Anything the user ruled out]

No children yet. Label: `hold`. Not executable.
```

## Leaf issue

```markdown
## Outcome
[Exactly one implementation, bug fix or unblocking artifact, in one sentence.]

## Why
[Brief context when the title and parents do not make it obvious.]

## Decisions that apply
- [Every settled rule this leaf must obey, with the actual values. Repeat it here even if the parent states it.]

## Do not
- [Every explicit prohibition relevant to this leaf]

## Scope
- [Work strictly required for this one outcome]

## Out of scope
- [Likely points of confusion]

## Examples
- Input: [what the user or system supplies] → Expected: [exact result]. Rejected: [the result the user said is wrong, if given].

## Edge cases
- [Each named or implied edge case, one line each. Each must appear again under acceptance criteria or validation.]

## Dependencies
- Blocked by: #123 — [required result and why]   (or `Blocked by: none`)
- Unlocks: [issue or outcome, when useful]

## Acceptance criteria
- [Observable evidence the one outcome works]
- [One line per edge case above]

## Validation
- [Targeted test, inspection or review evidence; browser checkpoint when a user flow is involved]

## Context
- Parent: #123
- Relevant decisions or interfaces: [links or inspected locations]
```

Do not guess file paths, APIs or test commands. Include them only when repository inspection supports them. Never write line counts or PR-size limits anywhere in an issue.

## Compact leaf

Only for genuinely small work with no edge cases of its own:

```markdown
## Outcome
[One sentence.]

## Decisions that apply
- [Rules with values]

## Acceptance criteria
- [Observable result]

## Validation
- [Evidence required]

Blocked by: #123 — [required result and why]   (or none)
Parent: #123
```

## Draft tree presentation

Before live creation, show the user a compact tree with titles, types and holds. Bracketed types are for the draft only and never go in live titles.

```text
Example V1 platform (root)
└── QP · Agent quoting platform                     [Product]
    └── QP · Agent setup and historical search      [Feature]
        ├── QP · Main quoting prompt                [Component, hold]
        └── QP · Saved chats and pricing settings   [Component]
            ├── QP · Store company pricing defaults [Task]
            └── QP · Persist chat overrides         [Task, blocked by: store defaults]
```

Then list:

- Why each parent exists.
- Every blocker and its owner.
- The first leaf the traversal reaches.
- Any leaf whose size is uncertain and what would settle it.
- Where the full issue bodies are (a local file the user can open).
- The decision ledger: each settled item and the issue that now holds it.

Do not repeat every issue body in the approval message.

## Agreed decision comment

One concise comment per coherent batch of agreements, on the most specific issue.

```markdown
## Agreed decision — [short description]

- Decision: [What the user decided or accepted, with precise values and boundaries.]
- Reason: [Rationale discussed, when given.]
- Changes: [Effect on scope, specification, acceptance criteria or dependencies.]
- Supersedes: [Earlier decision link and what changed, when applicable.]
- Affected issues: [Real issue links.]
```

After posting, update the affected issue bodies so they state the current agreement, link the comment from their context section, and summarize on the nearest shared parent when it affects several children. Preserve earlier comments as history.
