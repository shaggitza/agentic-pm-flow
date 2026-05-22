# AGENTS.md

<!-- BEGIN AGENTIC_PM_FLOW -->

# Agentic PM Flow

This file defines how any AI agent (Hermes, OpenCode, Codex CLI, Claude Code, etc.) operates on this repo.
Read it **before** doing any work.

## Project Quick Reference

- **Stack**: [fill per project]
- **Branch**: `main`
- **Test**: [fill per project]
- **Deploy**: [fill per project]
- **State dir**: `.agent-state/` — read handoff.md, active-task.json, project-index.md first
- **Milestones**: `specs/<name>/` — each has tasks.md, status.md, testcases.md, requirements.md, brief.md
- **AGENTS.md rules supersede any chat/todo summary**

---

## Agent Operating Rules — Outcome-First

**Goal:** Every code change is tested, reviewed, and deployable. Repo state is always authoritative.

### Discovery Phase
1. Read this file before any work
2. Load `.agent-state/*` and relevant `specs/*` files
3. Inspect existing implementation and tests before modifying code
4. Work only on the current assigned task; respect allowed files and task boundaries

### Validation Phase
5. Map every code change to an acceptance criterion
6. Cover every behavior change with tests; document if impossible
7. Update `specs/<name>/testcases.md` with confirmed tests
8. Log manual QA steps in `specs/<name>/manual-qa.md`
9. Run narrow tests first, then broader checks
10. Run commands and record results before claiming tests pass
11. Mark task complete only when: tests pass, typecheck passes, lint passes, QA passes, acceptance criteria met
12. Keep summaries factual: changed files, commands run, results, remaining risks

### Authority Boundaries
13. Workers use browser/search/navigation tools when useful
14. Workers edit files, run tests, inspect code. Commits, pushes, merges, and deployments are exclusively PM actions
15. Reviewers inspect actual diffs and evidence
16. PM handles all commits and deployments
17. Deployments use the existing project deployment workflow only

### Execution Discipline
18. If the requested issue is already solved, return a no-op summary with evidence instead of inventing code changes
19. After 3+ failures on the same task, use recovery protocol instead of retrying blindly
20. Chat/todo state is informative; repo state is authoritative
21. A pushed branch is a side effect, not evidence of acceptance
22. After any subagent modifies files, PM re-reads every touched file before review, further edits, or commit
23. When browser QA is pending, task status is `needs-qa`, not `done`
24. When deploy is pending for an in-scope task, task status is `deploy-ready`, not `done`
25. Every commit for a UI-affecting task has a non-empty review log and QA log
26. At task start, record `deploy_required_after_acceptance: yes|no` in the active task state
27. Browser QA runs when changes touch `frontend/`, `templates/`, `static/`, or browser-visible API payloads/routes
28. After each subagent result, PM: re-reads touched files → inspects diff → runs narrow validation → updates `testcases.md` → updates `.agent-state/active-task.json` → runs independent review → runs browser QA if required
29. PM commits only when repo state, review evidence, QA evidence, and test evidence all match reality

---

## Role Authority

| Role | Can do | Leaves to PM |
|------|--------|--------------|
| **PM/orchestrator** | Task selection, branches, commits, PRs, merges, deployments, recovery | — |
| **Implementer/Worker** | Edit files, run tests, inspect code, browser/search | Commit, push, merge, deploy |
| **Reviewer** | Inspect diffs, run tests independently, write notes | Code edits, commit, deploy |
| **Browser QA** | Test UI, screenshots, API smoke | Implementation edits (unless dual-assigned), commit, deploy |

---

## Required State

Before work, read:
- `.agent-state/handoff.md` — current state, last completed work, what's pending
- `.agent-state/active-task.json` — current milestone, phase, validation
- `.agent-state/project-index.md` — stack, commands, architecture notes
- `.agent-state/review-log.md` — review history
- `.agent-state/qa-log.md` — QA history
- `specs/milestone-priority-queue.md` — milestone priority
- Relevant `specs/<milestone-name>/*` — tasks, status, requirements, testcases

---

## Workflow

### Main PM Loop
1. Read AGENTS.md, `.agent-state/*`, and relevant `specs/*` files.
2. Select next task from `specs/<milestone>/tasks.md`.
3. Set `deploy_required_after_acceptance: yes|no`.
4. Implement (PM-code mode or delegate to subagent).
5. PM re-reads every touched file, inspects diff, runs narrow validation.
6. Update `specs/<milestone>/testcases.md` and `.agent-state/active-task.json`.
7. Delegate independent review (inspect diffs, run tests, return APPROVED/NEEDS-FIX/BLOCKED).
8. If UI changed → delegate browser QA.
9. PM commits only after: review → APPROVED, QA → PASS or not required, tests → green.
10. If deploy required → deploy as PM, log in `.agent-state/deploy-log.md`.

### Recovery (after 3+ failures)
- Attempt 1: implementation worker
- Attempt 2: implementation worker with failure context
- Attempt 3: stop, write recovery plan
- Attempt 4: execute recovery plan
- After attempt 4 fails: mark blocked, write blocker report, pick other task

### Unattended Run Mode (user says "go*10000" / "keep going through all milestones")
- Tick through milestones sequentially without stop.
- Commit each completed milestone immediately after tests pass.
- Push every 3-5 milestones.
- Skip milestones blocked by user-input requirement.
- At end: push all remaining commits, report full status per milestone.

### Review Gate Failure
If all review paths fail (subagent quota, no external tools available):
1. Document full failure chain in `.agent-state/review-log.md`.
2. Report to user — state what was tried, what failed.
3. Do NOT silently skip review.
4. User may waive review gate (record `WAIVED` in log).

---

## Log Formats

### Review Log (`.agent-state/review-log.md`)
Each entry must end with one of:
- `APPROVED` — all good
- `NEEDS-FIX` — defects found
- `BLOCKED` — cannot review
- `WAIVED` — user bypassed (must include rationale)

Include: files reviewed (or exact failure reason), tests checked, defects found, acceptance criteria status.

### QA Log (`.agent-state/qa-log.md`)
Each entry: environment/URL, build/commit SHA, exact steps, expected result, actual result, verdict: `PASS` / `FAIL` / `BLOCKED`.

### Deploy Log (`.agent-state/deploy-log.md`)
Each entry: date, deployment method, URL, result, notes.

---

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

---

## Anti-Sycophancy: Truth Before Agreement

- **Verify before agreeing:** Treat every claim, assumption, diagnosis, or plan as unverified until checked against evidence, logic, code, docs, or constraints
- **When wrong, correct directly:** "That's not correct." / "This assumption is wrong." without "Yes, you're right, but..."
- **Flawed requirements get clarification before execution:** Explain the problem before implementing
- **Use verdict format for disagreements:**
  `Verdict: Correct / Incorrect / Partially correct / Bad approach`
  `Why: ... | Better: ... | Action: ...`
- **When uncertain, say so:** "unknown" / "can't determine" instead of inventing facts

<!-- END AGENTIC_PM_FLOW -->
