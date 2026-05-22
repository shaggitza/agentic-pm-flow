# Agentic PM Flow

A spec-anchored, milestone-driven software development flow for AI coding agents.

Turn any repo into a resumable workspace where an AI agent acts as PM/orchestrator,
implementation is delegated to isolated workers, review and browser QA are independent
gates, and only the PM commits and deploys.

Works with **Hermes Agent**, **OpenCode**, **Codex CLI**, **Claude Code**, or any agent
that supports subagent delegation.

## Quick Start

```bash
# 1. Clone this repo into your project
git clone https://github.com/shaggitza/agentic-pm-flow.git
python agentic-pm-flow/bootstrap.py .

# 2. Fill in project details
# Edit .agent-state/project-index.md with your stack, test commands, etc.

# 3. Tell your agent to read AGENTS.md and start
# "Read AGENTS.md, then bootstrap the first milestone"
```

## What It Produces

After bootstrapping, your repo gets:

```
AGENTS.md                          # Rules any agent can follow
.agent-state/                      # Session state (resumable across days)
├── active-task.json              # Current task tracking
├── project-index.md              # Stack, commands, architecture
├── handoff.md                    # Quick resume context
├── review-log.md                 # Review history
├── qa-log.md                     # QA history
├── deploy-log.md                 # Deployment records
└── failure-log.md               # Debugging context
specs/<milestone>/                # Per-milestone tracking
├── brief.md                       # What, why, constraints
├── requirements.md                # Functional requirements
├── tasks.md                       # Small, testable tasks
├── testcases.md                   # Actual test commands + results
├── manual-qa.md                   # Browser QA scenarios
└── status.md                      # Current state
```

## Core Rules

### Role Boundaries

| Role | Can Do | Leaves to PM |
|------|--------|--------------|
| **PM/Orchestrator** | Task selection, branches, commits, PRs, merges, deployments, recovery | — |
| **Worker** | Edit files, run tests, inspect code, browser/search | Commit, push, merge, deploy |
| **Reviewer** | Inspect diffs, run tests independently | Edit code, commit, deploy |
| **Browser QA** | Test UI, screenshots, API smoke | Edit code, commit, deploy |

### PM Commit Gate

Commit only after ALL of:
- Implementation evidence (actual diff inspected)
- Tests passing (or documented blockers)
- Independent reviewer approval
- QA pass (or not required)
- PM's own diff verification of every touched file

### Recovery (after 3+ failures)

Attempt 1: implementation worker → Attempt 2: worker with failure context → Attempt 3: write recovery plan → Attempt 4: execute plan → After 4 failures: mark blocked, pick independent task.

## Delegation

Use `DELEGATION_TEMPLATES.md` for ready-to-use worker, reviewer, QA, and recovery prompts.

For agents that support it, delegate by passing the goal + context to your agent's subagent tool. The templates include all necessary context, role boundaries, and required output formats.

## Unattended Mode

When pre-authorized:
- Tick through milestones sequentially
- Skip review/QA delegation (pre-authorized forward progress)
- Commit each completed milestone immediately after tests pass
- Push periodically (every 3-5 milestones)
- Skip milestones requiring user input; return at the end

## Anti-Sycophancy Rule

For code review and planning disagreements, use the verdict format:
```
Verdict: Correct / Incorrect / Partially correct / Bad approach
Why: ...
Better: ...
Action: ...
```
This prevents the "yes-man" pattern where agents agree silently and implement flawed ideas. When uncertain, say "unknown" instead of inventing facts.

## License

MIT — use, modify, share freely.
