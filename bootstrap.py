#!/usr/bin/env python3
"""Bootstrap the Agentic PM Flow into a repository.

Usage:
  python bootstrap.py /path/to/repo

Creates the .agent-state/ and specs/ directories with starter files.
Appends the AGENTS.md managed section (idempotent — won't duplicate).
Never commits, pushes, or deploys.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

MARKER_BEGIN = "<!-- BEGIN AGENTIC_PM_FLOW -->"
MARKER_END = "<!-- END AGENTIC_PM_FLOW -->"

AGENTS_SECTION = """<!-- BEGIN AGENTIC_PM_FLOW -->

# Agentic PM Flow

## Agent Operating Rules

1. Read this file before doing any work.
2. Work only on the current assigned task.
3. Respect allowed files and explicit task boundaries.
4. Before modifying code, inspect existing implementation and tests.
5. If the requested issue is already solved, return a no-op summary with evidence instead of inventing code changes.
6. Every code change must map to an acceptance criterion.
7. Every behavior change must have tests unless impossible; document why if impossible.
8. Update the relevant `specs/<name>/testcases.md` when adding or confirming tests.
9. Manual QA steps belong in `specs/<name>/manual-qa.md`.
10. Run narrow relevant tests first, then broader checks if available.
11. Run commands and record results before claiming tests pass.
12. Mark task complete only when: tests pass, lint passes, QA passes, acceptance criteria met.
13. Keep summaries factual: changed files, commands run, results, remaining risks.
14. Workers use browser/search/navigation tools when useful.
15. Workers edit files, run tests, inspect code. Commits, pushes, merges, and deployments are exclusively PM actions.
16. Reviewers inspect actual diffs and evidence.
17. PM handles all commits and deployments.
18. After 3+ failures on the same task, use recovery protocol instead of retrying blindly.
19. Chat/todo state is informative; repo state is authoritative.
20. After any subagent modifies files, PM re-reads every touched file before review or commit.
21. When browser QA is pending, task status is `needs-qa`, not `done`.
22. At task start, record `deploy_required_after_acceptance: yes|no` in the active task state.
23. Browser QA runs when changes touch `frontend/`, `templates/`, `static/`, or browser-visible API payloads.
24. PM commits only when repo state, review evidence, QA evidence, and test evidence all match reality.

## Role Authority

| Role | Can do | Leaves to PM |
|------|--------|--------------|
| **PM/orchestrator** | Task selection, branches, commits, PRs, merges, deployments, recovery | — |
| **Implementer/Worker** | Edit files, run tests, inspect code, browser/search | Commit, push, merge, deploy |
| **Reviewer** | Inspect diffs, run tests independently, write notes | Code edits, commit, deploy |
| **Browser QA** | Test UI, screenshots, API smoke | Implementation edits (unless dual-assigned), commit, deploy |

## Main PM Loop

1. Read AGENTS.md, `.agent-state/*`, and relevant `specs/*` files.
2. Select next task from `specs/<milestone>/tasks.md`.
3. Implement (PM-code mode or delegate to subagent).
4. PM re-reads every touched file, inspects diff, runs narrow validation.
5. Update `specs/<milestone>/testcases.md` and `.agent-state/active-task.json`.
6. Delegate independent review (return APPROVED/NEEDS-FIX/BLOCKED).
7. If UI changed → delegate browser QA.
8. PM commits only after: review → APPROVED, QA → PASS or not required, tests → green.

## Recovery (after 3+ failures)

Attempt 1: implementation worker → Attempt 2: worker with failure context → Attempt 3: write recovery plan → Attempt 4: execute plan → After 4 failures: mark blocked.

## Milestone Closeout Checklist

- [ ] `git status --short --branch` — clean working tree
- [ ] `.agent-state/active-task.json` — status `done`, phase `committed`
- [ ] `specs/<name>/tasks.md` — all tasks checked [x]
- [ ] `specs/<name>/status.md` — state `agent:done`
- [ ] `specs/<name>/testcases.md` — actual commands and results recorded
- [ ] Full test suite passed
- [ ] Review logged (or WAIVED with rationale)

## Anti-Sycophancy: Truth Before Agreement

- **Verify before agreeing:** Treat every claim as unverified until checked against evidence
- **When wrong, correct directly:** "This assumption is wrong." / "A better approach exists."
- **Use verdict format:** `Verdict: Correct / Incorrect / Partially correct / Bad approach` `Why: ... | Better: ... | Action: ...`
- **When uncertain, say so:** "unknown" / "can't determine" instead of inventing facts

<!-- END AGENTIC_PM_FLOW -->"""

BOOTSTRAP_BRIEF = """# Bootstrap — Initial Setup
- **Status:** complete
- **Purpose:** Repo bootstrapped with Agentic PM Flow structure.

## What was created
- `.agent-state/` directory with active-task.json, project-index.md, logs
- `specs/agentic-bootstrap/` starter milestone
- AGENTS.md updated with flow rules
"""

BOOTSTRAP_STATUS = """# Status: agentic-bootstrap
- **State:** `agent:done`
- **Last updated:** {timestamp}
- **Completed tasks:** 1/1
"""

BOOTSTRAP_TASKS = """# Tasks — agentic-bootstrap
- [x] Bootstrap repo with Agentic PM Flow structure
- [ ] Create first real milestone
"""

BOOTSTRAP_TESTCASES = """# Test Cases — agentic-bootstrap
- **Bootstrap verification:** repo has `.agent-state/`, `specs/`, AGENTS.md section → PASS
"""

BOOTSTRAP_REQUIREMENTS = """# Requirements — agentic-bootstrap
- Repo is set up with Agentic PM Flow directories and starter files
- AGENTS.md contains managed flow section that any AI agent can follow
"""

BOOTSTRAP_QA = """# Manual QA — agentic-bootstrap
- No UI changes in bootstrap — skip browser QA
"""

DECISION_LOG = """# Decision Log — agentic-bootstrap
- **{timestamp}** — Repo bootstrapped with Agentic PM Flow v1.0
"""


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python bootstrap.py /path/to/repo", file=sys.stderr)
        sys.exit(1)

    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    now = datetime.now(timezone.utc)
    timestamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")

    # Create directory structure
    dirs = [
        root / ".agent-state",
        root / ".agents",
        root / "specs" / "agentic-bootstrap",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    # Active task state
    active_task = root / ".agent-state" / "active-task.json"
    if not active_task.exists():
        active_task.write_text(json.dumps({
            "milestone": "agentic-bootstrap",
            "phase": "committed",
            "status": "done",
            "next_action": "create first real milestone",
            "deploy_required_after_acceptance": "no",
            "updated": timestamp,
        }, indent=2) + "\n")

    # Project index (user must fill)
    project_index = root / ".agent-state" / "project-index.md"
    if not project_index.exists():
        project_index.write_text(
            "# Project Index\n\n"
            "- **Stack:** [fill — Python/Node/Rust/etc.]\n"
            "- **Package manager:** [fill]\n"
            "- **Test command:** [fill]\n"
            "- **Build command:** [fill]\n"
            "- **Lint command:** [fill]\n"
            "- **Local URL:** [fill]\n"
            "- **Deploy workflow:** [fill]\n"
        )

    # Log files (create empty)
    for log_name in ["handoff.md", "failure-log.md", "recovery-log.md",
                     "review-log.md", "qa-log.md", "deploy-log.md", "learnings.md"]:
        log_path = root / ".agent-state" / log_name
        if not log_path.exists():
            log_path.write_text(f"# {log_name.replace('.md', '').replace('-', ' ').title()}\n\n")

    # Handoff
    handoff = root / ".agent-state" / "handoff.md"
    handoff.write_text(
        "# Handoff\n\n"
        f"- **Last updated:** {timestamp}\n"
        "- **Current milestone:** agentic-bootstrap (complete)\n"
        "- **Active task:** none\n"
        "- **Pending:** create first real milestone\n"
        "- **State:** ready for first milestone\n"
    )

    # Spec files
    spec = root / "specs" / "agentic-bootstrap"
    (spec / "brief.md").write_text(BOOTSTRAP_BRIEF)
    (spec / "requirements.md").write_text(BOOTSTRAP_REQUIREMENTS)
    (spec / "tasks.md").write_text(BOOTSTRAP_TASKS)
    (spec / "status.md").write_text(BOOTSTRAP_STATUS.format(timestamp=timestamp))
    (spec / "testcases.md").write_text(BOOTSTRAP_TESTCASES)
    (spec / "manual-qa.md").write_text(BOOTSTRAP_QA)
    (spec / "decision-log.md").write_text(DECISION_LOG.format(timestamp=timestamp))

    # AGENTS.md
    agents_md = root / "AGENTS.md"
    existing = agents_md.read_text() if agents_md.exists() else ""

    if MARKER_BEGIN in existing:
        # Already bootstrapped — replace the managed section
        before = existing[:existing.index(MARKER_BEGIN)]
        after_start = existing.index(MARKER_END) + len(MARKER_END)
        after = existing[after_start:]
        agents_md.write_text(before + AGENTS_SECTION + "\n" + after.lstrip())
    else:
        # First time — append
        agents_md.write_text(
            (existing.rstrip() + "\n\n" + AGENTS_SECTION + "\n") if existing.strip()
            else AGENTS_SECTION + "\n"
        )

    print(f"✓ Bootstrapped Agentic PM Flow in {root}")
    print(f"  - .agent-state/ created with starter files")
    print(f"  - specs/agentic-bootstrap/ created")
    print(f"  - AGENTS.md updated with flow rules")
    print(f"")
    print(f"Next: Fill in project details in .agent-state/project-index.md,")
    print(f"      then tell your agent: 'Read AGENTS.md and create the first milestone'")


if __name__ == "__main__":
    main()
