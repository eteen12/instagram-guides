---
name: create-project
description: 'Turn a project idea, spec, transcript or roadmap into a GitHub issue tree layered Product → Feature → Component → Task, with one leaf issue per individual piece of functionality, executed top to bottom. Use when planning or creating epics, components, dependencies and leaves; not for implementing them.'
---

# Create Project

Turn the user's project into a GitHub issue tree that a fresh agent can walk from the root to the next piece of work without reading this chat. GitHub is the durable record. This skill designs the tree and, only after explicit approval, creates it. It never implements issues; `$init` does that.

## The hierarchy

Every tree has four named levels below the root. Below Task, a Task may hold Task children when a leaf turns out to need splitting; nest as deep as the work genuinely requires, no deeper.

| Level | Issue type | Internal name | What it is |
|---|---|---|---|
| Product | Product | product epic | One standalone system people use. Owns a two-letter tag. |
| Feature | Feature | feature epic | One capability inside a product. |
| Component | Component | component epic | One part of a feature that groups leaf issues, or a context-only hold. |
| Task | Task | leaf issue | Exactly one executable outcome, one PR. A Task with Task children is a parent, not executable; its childless Tasks are the leaves. |

"Epic" means any Product, Feature or Component. "Leaf" means a childless Task. A Task with children is a sub-task group. The root above all products is a plain issue with no tag and no type.

Rules:

- A product contains only features. A feature contains only components. A component contains only tasks. A task may contain tasks. Never skip a level.
- A feature belongs to one product and does not overlap another feature. A component belongs to one feature and does not overlap another component. If two parents would both own a piece of work, the split is wrong; fix the boundary.
- A component with one task is not a component; either it needs more tasks or the task belongs to a sibling.
- A hold is a Component with the `hold` label and no children. It keeps settled context for a discussion that has not happened. It is never executable.

## Titles and types

- Title is `TAG · Plain name`. TAG is the product's two-letter code, carried on every issue under that product. Nothing else in the title: no level word, no number, no parent name.
- Set the GitHub issue type on every issue. The type is the only place the level lives.
- Position inside a parent is the sub-issue order. Never number titles.
- New product tags are listed on the root issue before use.

Examples, all under the recipe product whose tag is `RB`:

| Title | Type |
|---|---|
| `RB · Recipe box app` | Product |
| `RB · Saving and searching recipes` | Feature |
| `RB · Saved recipes and serving sizes` | Component |
| `RB · Recipe import from websites` (label `hold`) | Component |
| `RB · Store a default serving size` | Task |
| `RB · Ask whether a serving change is for this recipe or all recipes` | Task |

Wrong: `H02 · Saving recipes`, `Epic: Saved recipes`, `RB.F2.C3.L1 · Store defaults`, `[Task] Store a default serving size`, `Saved recipes › Store defaults`.

## One leaf, one tiny piece of functionality

The goal of the tree is a leaf for every individual piece of functionality. A leaf (a childless Task) is the smallest piece of behaviour that can be built, tested and merged on its own: one rule, one field, one validation, one screen state, one endpoint, one error case, one bug fix, or one decision artifact that unblocks implementation. Default to splitting. When unsure whether something is one leaf or two, it is two.

- State the outcome in one short sentence that names one specific behaviour. If it needs "and", "or", "plus", "with", a comma list, or "handle/support/manage X" (which hides several behaviours), split it.
- Name test: the title names one specific thing a user or system can observe, such as `Reject a recipe with no ingredients` or `Show the empty state when no recipes exist`. A title like `Recipe validation`, `Serving settings` or `Build the recipes page` is a component, not a leaf.
- Independence test: if one part could be built, reviewed, merged, reverted or handed off without the other, they are separate leaves.
- Smallest-slice test: if a smaller piece of the outcome would still be useful or testable on its own, that smaller piece is the leaf and the rest becomes sibling leaves.
- Each distinct rule, branch, edge case with its own behaviour, or variant (create vs edit vs delete, success vs each failure) is its own leaf unless it cannot be shipped or tested without the other.
- Tests, migrations, config and small docs that prove that one behaviour stay inside the leaf. They are the definition of done, not extra outcomes.
- Split by behaviour, not by file or layer. A leaf is a thin slice through whatever layers that one behaviour touches; "the backend half" and "the frontend half" of one behaviour are not two leaves.
- A component with many small leaves is the intended shape. A component with two or three large leaves usually means the leaves are still bundles.

## Size

The 400-line figure exists to enforce the rule above, not to describe a typical leaf. Internal planning ceiling: one leaf is at most roughly 400 changed lines including tests, and most leaves should be well under it. Reaching the ceiling is a warning sign that the leaf holds more than one piece of functionality; look for the split before accepting it. Never merge small leaves together to get closer to the ceiling. Ground estimates in inspected code, not guesses.

Never write the number, a line budget, or a PR-size rule into any GitHub issue body, comment or acceptance criterion. Issues describe outcome, scope and evidence. If a leaf grows during implementation, split off the extra behaviour into a new leaf rather than letting the leaf widen; the ceiling is never a reason to drop necessary work.

## Carry the chat into the issues

The issues must hold everything the conversation settled, so an agent never needs the chat. Thin issues fail the quality gate.

Before drafting, go back through the whole available conversation, not just the latest messages, and collect every one of these:

- Decisions: values, rules, defaults, orders of operations, names.
- Explicit do-nots: anything the user said not to do, not to show, not to infer, not to treat as truth.
- Explicit must-dos: behaviours the user required, including how something should respond or fail.
- Examples the user gave: the exact scenario, the expected result, and the result they rejected.
- Edge cases the user named or that follow from a decision: these become acceptance criteria and tests on the leaf that owns them.
- Rejected alternatives and why, so the next agent does not propose them again.
- Open questions the user deferred, marked as deferred with who decides.
- References and locations: every URL, doc, dashboard, design file, chat thread, note, ticket or PR mentioned; absolute local paths on [your name]'s machine (repos, folders, files, sample data, scripts); how to run or build things locally (commands, ports, env files by name, test accounts by name); external services, project IDs and environments. Give each one with what it is and why the leaf needs it.

Place each item on the issue that owns it:

- Project-wide decisions on the root.
- Product-wide on the product epic; feature-wide on the feature epic; shared across leaves on the component epic.
- Everything specific to one outcome on that leaf, in its scope, acceptance criteria or validation.
- When a rule affects several leaves, the parent states it once and every affected leaf repeats the part it must obey.

Write it in full sentences with the actual values and examples, not pointers to a file or chat. Keep rationale when the user gave one.

Err on the side of too much context. Put every reference and location from the chat on the issue that needs it, written out in full (exact URL, exact absolute path, exact command), so an agent can pick up any leaf and start without asking where anything is. Mark local paths as on [your name]'s machine. Never put secret values (keys, tokens, passwords) in an issue; name where they live instead, such as the env file or vault entry.

## Everything filed is a decision

Every issue is executed as settled direction, so nothing in it may be made up, assumed or inferred. Each value, rule, name, order, scope line and acceptance criterion must trace to something [your name] decided.

- Whenever you would fill a gap yourself (a proposal, a default, an inferred rule, a guessed value, an assumed scope or order, a sensible-seeming edge-case behaviour), do not write it into the draft as fact. Raise it to [your name] as a proposal: what you'd suggest, why, and the alternatives.
- Collect these as an open-proposals list and put them to [your name] before filing. Each one becomes a decision once they accept, change or reject it; record their answer in the decision ledger.
- Nothing is filed while the open-proposals list has anything on it. No issue may contain a proposal, a "TBD", a "probably" or a placeholder value. The only exception is a question [your name] explicitly deferred, recorded as deferred with who decides.


## Top-to-bottom execution

The tree is a route walked one leaf at a time. An agent starts at the root, descends into each product, feature and component in listed order, and takes the first leaf that is not done. When it finishes, it scans from the root again. This repeats until nothing remains.

- Every parent lists its direct children in execution order with prerequisites first.
- Every leaf states its blockers as `Blocked by #123 — required result and why`, or `Blocked by: none`. List position never implies a blocker; only explicit blockers do.
- When a leaf is blocked by another leaf in this tree, the agent goes to that blocker, implements it, then comes back and continues the leaf it left. If the blocker has its own blockers, it follows them the same way, depth first, and unwinds back. Nothing is skipped.
- When an agent discovers mid-implementation that it depends on something not yet built, it records the dependency on both issues, implements the dependency, then returns. The tree is corrected, not worked around.
- Blockers that need a human (a decision, access, an external approval) name their owner on the leaf. How the agent handles waiting on a human is defined by the execution skill, not here; this skill only makes the blocker and its owner explicit.
- Blockers across branches are recorded on the affected leaf and summarized on the nearest shared parent, so the detour is visible from above.
- Skip completed work. Dependencies are explicit, directional and free of cycles.
- The root issue carries this traversal rule so Init can find it without this skill.

## Source of truth

- Live GitHub wins over notes, transcripts and handoffs. Refresh before reading and again before writing.
- Reuse or reshape existing issues rather than duplicating them. Retired trees stay out unless the user says otherwise.
- Keep the user's stated scope. Record unrequested ideas as exclusions, not new issues.
- Never create repositories, write code, dispatch implementers or start `$init` from this skill.

## Build the tree

1. Establish the outcome, completion criteria, constraints, non-goals, target repository and required human actions.
2. Collect the chat context per the section above into a decision ledger.
3. Inspect enough current code and issues to separate new work from existing behaviour.
4. Identify the products. Assign or look up each tag.
5. Under each product, list the features. Check that none overlap.
6. Under each feature, list the components. Check that none overlap and each will hold at least two leaves, or is an explicit hold.
7. Under each component, write the leaves: one per individual piece of functionality. Run the name, independence and smallest-slice tests on every one and split until each passes, then check the size ceiling.
8. Distribute every ledger item onto the issue that owns it. Anything left over means a missing issue or a missing section.
9. Order every parent's children by dependency. Record every blocker and its owner.
10. Raise every open proposal to [your name] and get their decision on each. Fold the answers into the ledger and the draft.
11. Run the quality gate.
12. Show the draft and stop.

## Approval gate

Nothing goes to GitHub until the user has seen the full draft and said yes in this chat.

The draft must show:

- The complete tree with titles, types and hold markers.
- Every blocker and who owns it.
- The first leaf the traversal reaches.
- Any leaf whose size is still uncertain and what would settle it.
- The exact body text for every issue, in a local file the user can open.
- The decision ledger with each item's destination issue, so the user can see nothing was dropped.
- The open-proposals list, which must be empty. If anything is still open, raise it and wait; do not ask for approval to file.

A request to plan, propose or explain is read-only. Approval of the tree is not approval to implement. Approval of one draft does not carry over to a changed draft; show the change and ask again.

## Keep agreed decisions on GitHub

Decisions settled after the issues exist must also reach GitHub. After each batch:

1. Post one decision comment on the most specific issue: what was decided, why, what it supersedes, affected issues. Use the format in `references/issue-formats.md`.
2. Update the affected issue bodies so each describes the current agreed work. Comments keep history; bodies state the present.
3. Project-wide decisions go on the root; shared ones are summarized on the nearest shared parent and repeated on affected leaves.
4. Re-read and confirm the save. Report any item that is still only in chat.

A local note is not a sync.

## Quality gate

Before showing a draft, verify:

- Product, Feature, Component, then Tasks; sub-tasks only where a leaf genuinely needed splitting, and every issue sits at the right level.
- No feature overlaps another feature; no component overlaps another component.
- Every leaf is one specific piece of functionality: its title names one observable behaviour, and it passes the name, independence and smallest-slice tests. No leaf bundles several rules, variants or failure cases.
- Every leaf is well under the internal size ceiling or is flagged as uncertain; any leaf near the ceiling has been checked for a further split.
- Every parent is completed by its children; nothing is missing.
- Every blocker is explicit, owned and acyclic.
- Walking the tree from the root, detouring through blockers, reaches the stated first leaf.
- Every ledger item has a destination issue, and every explicit do-not, must-do, example and edge case appears in full on the issue that owns it.
- Every URL, local path, command and service reference from the chat appears in full on each issue that needs it, with no secret values.
- Nothing in any issue is a proposal, assumption, inference or placeholder; every item traces to a decision [your name] made, and the open-proposals list is empty.
- Titles are `TAG · name` only; types are set; holds are labelled.
- No size numbers or PR budgets appear in any issue text.
- A fresh agent entering at any leaf can read upward and know what to do, what not to do, and why.

## Create and verify

After approval:

1. Refresh repository, issues and project board.
2. Create products, features, components and leaves with their full bodies and types.
3. Link native sub-issues at every level, in execution order.
4. Add blockers as written in the draft.
5. Add new products to the project board; let board workflows pull in children.
6. Post decision comments and update bodies as above.
7. Re-read every created object. Verify titles, types, hierarchy, order, blockers, decision links and that the body matches the approved draft. Replace all draft identifiers with real issue numbers.
8. Report the root, every created issue, the blockers, pending syncs and the first leaf.

Put stable definitions in bodies. Reserve comments for decisions and changes.

## Handoff to Init

- Name the first leaf the traversal reaches and why it is next.
- Confirm the recorded decisions are on GitHub; list anything still pending.
- State that tree approval did not authorize implementation.
- Direct the next session to run `$init` on that leaf.
