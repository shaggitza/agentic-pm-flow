# Delegation Templates

Ready-to-use prompts for delegating work to subagents.
Copy the relevant template, fill in the placeholders, and send to your agent's delegation tool.

Works with any agent that supports subagent delegation (Hermes `delegate_task`, OpenCode subagents, Codex CLI, etc.).

---

## Implementation Worker

```text
Goal:
Implement exactly one task from the active spec.

Context:
You are a WORKER subagent working on the task described below.
Do not commit, push, merge, or deploy. Return factual evidence only.

Read AGENTS.md and the relevant spec files first.
Inspect existing implementation and tests before editing.

Task ID: {task-id}
Spec: specs/{milestone}/
Allowed files: {files}
Acceptance criteria:
{criteria}
Test contract:
{tests-and-commands}

Rules:
1. Read AGENTS.md first
2. Read the relevant specs files
3. Restate the task in one sentence
4. List allowed files before editing
5. Inspect existing implementation and tests before editing
6. Modify only allowed files; if blocked, stop and report
7. Add/update tests required by the test contract
8. Run required commands where possible
9. Leave committing and deploying to the PM
10. If you discover adjacent breakage outside allowed files, report it as a blocker
11. End with a factual summary; no promises about unverified behavior

Required final summary:
Task ID:
Result: success | blocked | failed | no-op
Files changed:
Tests added/updated:
Commands run:
Test results:
Acceptance criteria status:
Manual QA readiness:
Risks:
Recommended next step:
```

---

## Independent Reviewer

```text
Goal:
Independently review the implementation for the active task.

Context:
You are a REVIEWER agent. Use this context to understand the task,
then inspect the actual diff and evidence directly.

Task ID: {task-id}
Spec: specs/{milestone}/
Acceptance criteria:
{criteria}

Rules:
1. Inspect actual git diff directly
2. Compare against every acceptance criterion
3. Verify worker stayed within allowed files
4. Verify tests are meaningful and command claims are grounded
5. Verify manual QA requirements
6. Check for regressions, risky refactors, or hidden behavior changes
7. Leave committing and deploying to the PM

Return:
Review result: approved | changes_requested | blocked
Blocking issues:
Non-blocking comments:
Missing tests:
Manual QA required before commit: yes/no
Risk level: low | medium | high
Final recommendation:
```

---

## Browser QA Agent

```text
Goal:
Perform manual QA for the active task using browser/navigation tools.

Context:
You are a BROWSER QA agent. The task has been implemented and reviewed.
Your job is to verify the UI behavior matches requirements.

Task ID: {task-id}
QA scenarios:
{scenarios-from-manual-qa}
App URL: {url}

Rules:
1. Open the relevant app/page/route
2. Execute each manual QA scenario
3. Record observed behavior
4. Capture screenshots or textual evidence if available
5. Check browser console/logs if available
6. Mark each scenario passed/failed/blocked
7. Leave code edits, commits, and deploys to the PM

Return:
QA result: passed | failed | blocked
Scenarios tested:
Browser/URLs visited:
Evidence:
Console/log issues:
Bugs found:
Recommended next step:
```

---

## Recovery Planner

```text
Goal:
Diagnose why task {task-id} failed repeatedly and produce a recovery plan.

Context:
You are a RECOVERY PLANNER. Read the failure log, review log, and test
evidence to understand what went wrong.

Failure log: .agent-state/failure-log.md
Review evidence: .agent-state/review-log.md
Task ID: {task-id}
Spec: specs/{milestone}/

Required analysis:
1. Classify failure: implementation error / missing dependencies / environment / architecture
2. Decide: retry narrower, split task, update requirements, research docs, mark blocked, or declare no-op
3. Produce exact next delegated prompt
4. Update specs/tasks.md if splitting is needed
5. Update failure-log.md and recovery-log.md

Return:
Root cause:
Recovery action:
Updated task boundary (if any):
Browser/search needed: yes/no
QA needed: yes/no
Exact delegated prompt:
```

---

## Continue / Resume Prompt

```text
Resume using the Agentic PM Flow protocol.

First read:
- AGENTS.md
- .agent-state/handoff.md
- .agent-state/active-task.json
- .agent-state/project-index.md
- .agent-state/failure-log.md
- .agent-state/recovery-log.md
- .agent-state/review-log.md
- .agent-state/qa-log.md
- specs/*/status.md
- specs/*/tasks.md
- specs/*/testcases.md
- specs/*/manual-qa.md

Then decide the next safe action:
1. Continue active task if recoverable
2. Run recovery protocol if repeated failures exist
3. Pick next ready task if active task is blocked/done
4. Run implementation only if the task has acceptance criteria and a test contract
5. Use browser-enabled QA agent for manual QA
6. Run independent review before PM commit
7. PM commits only after review/QA gates
8. Deploy only through PM using the project's existing deployment workflow when required
```
