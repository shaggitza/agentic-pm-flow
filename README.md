# Agentic PM Flow

A **spec-anchored, milestone-driven software development flow** for AI coding agents.

Turn any repo into a resumable workspace where an AI agent acts as PM/orchestrator,
implementation is delegated to isolated workers, review and browser QA are independent
gates, and only the PM commits and deploys.

## Compatibility

This repo follows the **Agent Skills** format — a standard shared by:

| Agent | How it loads this skill |
|-------|------------------------|
| **Hermes Agent** | `/skill agentic-pm-flow` or auto-load via `related_skills` |
| **Claude Code** | `/plugin marketplace add shaggitza/agentic-pm-flow` |
| **Codex CLI** | Clone to `~/.codex/skills/` and symlink |
| **OpenCode** | Clone to `~/.opencode/skills/` |

If your agent reads `SKILL.md` + `AGENTS.md`, it works.

## Quick Install

### For any Agent Skills-compatible tool

```bash
# Universal install
git clone https://github.com/shaggitza/agentic-pm-flow.git ~/.agent-skills/agentic-pm-flow
```

### For Claude Code

```
/plugin marketplace add shaggitza/agentic-pm-flow
/plugin install agentic-pm-flow
```

### For Hermes Agent

The skill auto-loads when you trigger project-management keywords ("bootstrap", "milestone", "spec", "delegate implementer", "review before commit").

## Quick Start

```bash
# Clone this repo into your project
git clone https://github.com/shaggitza/agentic-pm-flow.git
python agentic-pm-flow/scripts/bootstrap.py .

# Fill in project details
# Edit .agent-state/project-index.md with your stack, test commands, etc.

# Tell your agent to start
# "Read AGENTS.md, then bootstrap the first milestone"
```

## What You Get

After bootstrapping, your repo gets:

```
AGENTS.md                          # Rules any agent can follow
.agents/                           # Role-specific instructions
.agent-state/                      # Session state (resumable across days)
├── active-task.json              # Current task tracking
├── project-index.md              # Stack, commands, architecture notes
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

| Role | Can Do | Cannot Do |
|------|--------|-----------|
| **PM/Orchestrator** | Task selection, branches, commits, PRs, merges, deployments | Skip review/QA without waiver |
| **Worker** | Edit files, run tests, inspect code, browser/search | Commit, push, merge, deploy |
| **Reviewer** | Inspect diffs, run tests independently | Edit code, commit, deploy |
| **Browser QA** | Test UI, screenshots, API smoke | Edit code, commit, deploy |

### PM Commit Gate

Commit only after ALL of:
- Implementation evidence (actual diff)
- Tests passing (or documented blockers)
- Independent reviewer approval
- QA pass (or not required)
- PM's own diff verification

### Recovery (after 3+ failures)

Attempt 1: implementation worker → Attempt 2: worker with failure context → Attempt 3: write recovery plan → Attempt 4: execute plan → After 4 failures: mark blocked, pick independent task.

## Delegation

Use `references/delegation-templates.md` for ready-to-use worker, reviewer, QA, and recovery prompts.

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

## File Structure

```
agentic-pm-flow/
├── SKILL.md                        # Skill definition (Agent Skills standard)
├── AGENTS.md                       # Injected into target repo on bootstrap
├── README.md                       # This file
├── LICENSE                         # MIT
├── scripts/
│   └── bootstrap.py               # Bootstrap script for any repo
└── references/
    └── delegation-templates.md    # Ready-to-use delegation prompts
```

## License

MIT — use, modify, share freely.
