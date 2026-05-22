---
name: agentic-pm-flow
description: "Use when bootstrapping or operating a spec-anchored, milestone-driven software development flow with AI coding agents — PM-gated commits, delegated implementation, independent review, browser QA, and deployment gates."
version: 1.0.0
author: Shaggi
license: MIT
metadata:
  tags: [software-development, project-management, delegation, qa, review, github]
  related_skills: [writing-plans, test-driven-development, requesting-code-review, github-issues, github-pr-workflow]
  compatible_with: [hermes-agent, opencode, codex-cli, claude-code]
---

# Agentic PM Flow

## Overview

**Goal:** Turn any repo into a resumable agentic software-delivery workspace where an AI agent acts as PM/orchestrator, implementation is delegated to isolated workers, review and browser QA are independent gates, and only the PM commits and deploys.

Works with **Hermes Agent**, **OpenCode**, **Codex CLI**, **Claude Code**, or any agent that supports subagent delegation.

## When to Use

Load this skill when the user asks to:

- set up an agentic project-management flow in a repo;
- manage software work through milestones/specs/tasks;
- delegate implementation to subagents/workers;
- require browser/manual QA before commits;
- enforce independent code review before PM commits;
- ensure deployments are PM-only;
- resume a partially completed agent-managed project after context loss or failures.

Use the product repo's own `AGENTS.md` as the source of truth for workers once bootstrapped — this skill bootstraps the structure, the repo-local files drive execution.

## Quick Start

```bash
# Clone this skill repo and bootstrap your project
git clone https://github.com/shaggitza/agentic-pm-flow.git
python agentic-pm-flow/scripts/bootstrap.py .

# Fill in project details
# Edit .agent-state/project-index.md with your stack, test commands, etc.

# Tell your agent to start
# "Read AGENTS.md, then bootstrap the first milestone"
```

## Authority Rules

**Goal:** Clear role boundaries that prevent unauthorized commits, deployments, or process violations.

| Role | Responsible for | Leaves to PM |
|------|----------------|--------------|
| **PM/orchestrator** | Task selection, branches, commits, PRs, merges, deployments, recovery decisions | — |
| **Subtask worker** | File inspection, editing allowed files, running tests, browser/search/navigation tools, factual summaries | Commits, pushes, merges, deployments |
| **Reviewer** | Inspecting actual diffs and evidence, rejecting implementer summaries | Code edits, commits, deploys |
| **Browser QA** | Testing UI/browser behavior independently, screenshots, API smoke tests | Implementation edits (unless dual-assigned), commits, deploys |

**PM commit gate:** Commit only after implementation evidence, tests passing (or documented blockers), reviewer approval, QA pass (or not required), and PM diff verification all align.

**Deployment gate:** Every deployment goes through the project's existing deployment workflow, logged in `.agent-state/deploy-log.md`. PM executes deployments directly.

**External software rule:** Bootstrap `agentic-pm-flow` first before any ad-hoc editing. Work through specs, task boundaries, review, QA, and PM-gated commits.

**Git ownership rule:** Before modifying any external project, verify it's in a Git repo under your control. For third-party software, fork it first. Floating patches in untracked directories are not acceptable.

## Autonomy Level

**High Autonomy (default, "do-it-for-me"):** Once a milestone or task list is approved, proceed autonomously through multiple tasks. Don't stop for intermediate confirmations between tool calls or small implementation steps unless a security gate or major architectural decision is reached. Combine results and report progress in batches.

**Unattended Run Mode** (when pre-authorized for full unattended execution):
- Keep a `todo` list of ALL milestones and tick through them sequentially
- Skip review/QA delegation — pre-authorized forward progress
- Commit each completed milestone immediately after verifying tests pass
- Push every 3-5 milestones so work survives interruption
- For confirmed no-op milestones (feature already done): document, commit, continue
- For blockers requiring user input: skip and continue with the next independent milestone, return to blocked ones at the end
- At the end: push all remaining commits, report full status per milestone

## Bootstrap Procedure

**Goal:** A bootstrapped repo with role files, state directory, and a starter milestone that any agent can follow.

### Pre-Bootstrap: Git Verification
1. Confirm the target is inside a Git repository
2. Verify the remote belongs to the right user or organization
3. For third-party software, fork first or verify existing fork access
4. If the repo has no Git/remotes, set that up first — floating patches are not acceptable

### Bootstrap Command
```bash
python scripts/bootstrap.py <repo-directory>
```

The PM then:
1. Inspects the generated files
2. Fills repo-specific stack/commands in `.agent-state/project-index.md`
3. Creates the first milestone under `specs/<milestone>/`
4. Creates GitHub labels/issues if write access is available
5. Enriches AGENTS.md for cross-agent compatibility with embedded rules
6. Stops before implementation unless explicitly asked to continue

The script is conservative: it creates missing files, preserves existing content, and appends a managed section to `AGENTS.md`.

### What Gets Created

```
AGENTS.md                          # Rules any agent can follow
.agents/                           # Role-specific instructions (Hermes-readable)
.agent-state/                      # Session state (resumable across days)
├── active-task.json              # Current task tracking
├── project-index.md              # Stack, commands, architecture notes
├── handoff.md                    # Quick resume context
├── failure-log.md               # Debugging context
├── recovery-log.md              # Recovery history
├── review-log.md                 # Review history
├── qa-log.md                     # QA history
├── deploy-log.md                 # Deployment records
└── learnings.md                  # Accumulated knowledge
specs/agentic-bootstrap/          # Starter milestone
├── brief.md                       # What, why, constraints
├── requirements.md                # Functional requirements
├── tasks.md                       # Small, testable tasks
├── testcases.md                   # Actual test commands + results
├── manual-qa.md                   # Browser QA scenarios
├── decision-log.md               # Architectural decisions
└── status.md                      # Current state
```

## Main PM Loop

**Goal:** Steady progress through the milestone queue with verified quality gates at each stage.

### Discovery Phase
1. Read `AGENTS.md`, `.agent-state/*`, and active `specs/*` files
2. If not bootstrapped, run bootstrap/intake and stop before product implementation
3. If no milestone exists, create one with 3-10 small tasks
4. When the user references an existing plan or milestone: reconcile scope before coding. Read the referenced source document, inspect the existing milestone/tasks/branch, and update the milestone to cover the requested scope before selecting work
5. If no active task exists, select one ready task and create a branch/worktree
6. At task start, record `deploy_required_after_acceptance: yes|no`

### Execution Phase
7. Decide execution mode:
   - **PM-code mode** for context-heavy implementation, upstream API alignment, integration work, tricky debugging, or any task where losing local reasoning degrades quality
   - **Worker-code mode** only for narrow, leaf-like implementation tasks where the task contract fully captures needed context
   Delegation: exactly one task per worker
8. After implementation returns (worker or PM), the PM re-reads every touched file, inspects the actual diff, runs narrow validation, and updates `testcases.md` plus `.agent-state/active-task.json`

### Verification Gates
9. For generated visual artifacts (SVG/PNG/HTML/mockups): regenerate the artifact and verify the rendered output directly, not just the source diff
10. For geometry/routing/CAD-like changes: encode physical invariants before review — route continuity, overlap avoidance, explicit transitions, clearance budget
11. Delegate independent review. If all review paths fail, document the failure chain and report to the user. Only the user may waive the review gate
12. For UI/browser behavior or browser-visible API payloads: delegate browser QA and log in both milestone QA docs and `.agent-state/qa-log.md`
13. PM commits only when repo state, review log, QA log, and test evidence all match reality
14. If deployment is required: deploy as PM, record every attempt in `.agent-state/deploy-log.md`
15. After failures: use recovery protocol instead of retrying unchanged prompts

### Recovery Protocol
- Attempt 1: implementation worker
- Attempt 2: implementation worker with explicit failure/review/QA context
- Attempt 3: stop implementation and plan recovery
- Attempt 4: execute recovery plan
- After attempt 4 fails: mark `blocked`, write blocker report, pick another independent task

## Delegation

Use the templates in `references/delegation-templates.md` for:
- Implementation worker
- Independent reviewer
- Browser QA agent
- Recovery planner
- Continue/resume prompt

For agents that support it, delegate by passing the goal + context to the agent's subagent tool. The templates include all necessary context, role boundaries, and required output formats.

## Milestone Closeout Checklist

Before calling a milestone "done":
- [ ] `git status --short --branch` — clean working tree
- [ ] `git branch --no-merged main` — nothing dangling
- [ ] `git log --oneline origin/main..main` — nothing unpushed
- [ ] `.agent-state/active-task.json` — status `done`, phase `committed`, next_action matches reality
- [ ] `specs/<name>/tasks.md` — all tasks checked [x]
- [ ] `specs/<name>/status.md` — state `agent:done`
- [ ] `specs/<name>/testcases.md` — actual commands and results recorded
- [ ] Full test suite passed (record count)
- [ ] Review logged (or WAIVED with rationale)

## Anti-Sycophancy: Truth Before Agreement

- **Verify before agreeing:** Treat every claim, assumption, diagnosis, or plan as unverified until checked against evidence, logic, code, docs, or constraints
- **When wrong, correct directly:** "That's not correct." / "This assumption is wrong." without "Yes, you're right, but..."
- **Flawed requirements get clarification before execution:** Explain the problem before implementing
- **Use verdict format for disagreements:**
  ```
  Verdict: Correct / Incorrect / Partially correct / Bad approach
  Why: ...
  Better: ...
  Action: ...
  ```
- **When uncertain, say so:** "unknown" / "can't determine" instead of inventing facts

## Watch For (Common Patterns)

**Goal:** Recognize and handle recurring edge cases without reinventing the response each time.

### Authority & Process
1. **Unauthorized commits.** Only the PM commits. Workers and reviewers leave commits to the PM.
2. **Skipped browser QA.** UI/routing/auth/forms need browser-enabled QA before commit.
3. **Overwriting existing repo files.** Preserve useful content; append/reconcile managed sections.

### Task Design
4. **Task too broad.** Slice into small, testable, resumable tasks.
5. **Retrying blindly.** After failures, use recovery protocol instead of retrying unchanged prompts.

### External Code
6. **Ad-hoc edits outside the flow.** Bootstrap `agentic-pm-flow` first — no one-off patching.
7. **Working outside controlled Git.** For third-party projects, fork first. Unpacked source trees need a Git remote/branch strategy before modification.

### Environment & Testing
8. **Docker-context test failures.** Verify the `tests/` directory is not excluded in `.dockerignore`.
9. **Environment mismatch in delegation.** Subagents run in isolated environments. Use project-standard containerized testing when available.
10. **Setuptools/pkg_resources errors in Python 3.12+.** In slim environments, install `setuptools` (pinned `<70` for legacy compatibility).

### Delegation & Context
11. **Context collapse in coding delegation.** For non-trivial implementation work, subagents lose accumulated context and may produce plausible-but-wrong code. Use context-aware delegation tools when available, or switch to PM-code mode.
12. **Private-helper coupling across modules.** When a new feature needs logic similar to existing code, don't import underscore-prefixed helpers from sibling modules. Extract a public shared helper or keep a local resolver.
13. **Fake model routing confidence.** A delegated prompt saying "use model X" doesn't prove it was used. Verify runtime capabilities first.

### Testing & Migrations
14. **Exact-equality assertions on registry/spec lists.** When adding entries to a registry, prefer `assert 'new_item' in list` over exact list equality.
15. **Dict-vs-attribute mismatch on refactored result objects.** When return types change, verify downstream callers with `git grep` after refactoring container types.
16. **Test baseline comparison for refactoring regressions.** Before assuming your branch introduced failures, compare with `main` — failures present in both are pre-existing.

### Scope & Housekeeping
17. **Scope drift from adjacent issue lists.** When a milestone exists, reconcile the referenced analysis first rather than picking items from a general issues file.
18. **Stale branches after merge.** Delete local branch and offer to delete remote after merging.
19. **Preview and build divergence.** When an API has preview (2D) and generate (3D) endpoints, ensure the same routing plan feeds both.
20. **Post- unattended milestone tracking reconciliation.** After unattended runs, run the closeout protocol before declaring milestones done.

## Verification Checklist

After bootstrapping a repo:
- [ ] `AGENTS.md` contains PM/worker/reviewer/QA/deployment rules
- [ ] `.agents/*` role files exist
- [ ] `.agent-state/active-task.json` exists and parses as JSON
- [ ] `.agent-state/project-index.md` records stack/commands or explicit unknowns
- [ ] `specs/agentic-bootstrap/*` exists as a starter milestone
- [ ] Existing files were preserved
- [ ] PM has stopped before product implementation unless explicitly told to continue

## License

MIT — use, modify, share freely.
