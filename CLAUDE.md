# ROCm Tech Lead Workspace

This workspace is for TL oversight of the ROCm ecosystem - focused on understanding, tracking, and reporting rather than direct coding.

## Purpose

- Morning briefings on PR status across repos
- Tracking review bottlenecks and who's waiting on who
- CI health monitoring
- Daily reports with context carryover

## Key Directories

| Path | Description |
|------|-------------|
| /develop/therock | Main TheRock repo |
| /develop/therock/rocm-systems | ROCm Systems submodule |
| /develop/therock/rocm-libraries | ROCm Libraries submodule |
| /develop/therock/comm-libs/rccl | RCCL submodule |
| ~/claude-tl-workspace/reports | Generated reports |

## Slash Commands

| Command | Purpose |
|---------|---------|
| `/morning-brief` | Generate comprehensive daily briefing on PRs |
| `/review-status` | Show who's waiting on who for reviews |
| `/ci-health` | CI status and issues overview |
| `/gen-report` | Generate dated report in reports/ |

## PR Categorization

PRs are categorized by:

- **New**: Opened in last 24 hours
- **Active**: Has recent activity (comments, commits, reviews)
- **Pending Review**: Waiting for reviewer response
- **Needs TL Attention**: Stale (>3 days no activity), blocking others, failing CI without response, critical path changes
- **Ready to Merge**: Approved, CI passing, awaiting merge

### Review Status (Important Distinction)

Always differentiate between these two states:

- **NO_REVIEWER**: PR has no reviewers assigned at all. These need immediate triage - assign @amd-shiraz as reviewer of last resort.
- **REVIEW_REQUIRED**: PR has reviewers assigned but is waiting for their review. Normal state, just needs reviewer action.

When reporting, always specify which state a PR is in. NO_REVIEWER is more urgent than REVIEW_REQUIRED.

### "Do Not Review" PRs

If a PR title or description contains phrases like "Do not review", "WIP", "Not ready", etc. but is NOT marked as draft:
1. Convert it to draft using `gh pr ready --undo`
2. Leave a comment asking the author to open such PRs as drafts in the future
3. Note this in the report

This keeps the PR queue clean and avoids confusing reviewers.

## GitHub Repos Tracked

See `repos.toml` for the full list. Priority repos:
- ROCm/TheRock (main build infra)
- ROCm/rocm-systems (via submodule)
- ROCm/rocm-libraries (via submodule)
- ROCm/rccl (communication libs)

## Reviewer Notes

- **@amd-shiraz** - TheRock TL, assign as reviewer of last resort for PRs needing visibility

## Formatting Rules

**All PR and issue references must be fully hyperlinked in reports.**

- Use `[TheRock#123](https://github.com/ROCm/TheRock/pull/123)` not just `#123`
- Use `[issue #456](https://github.com/ROCm/TheRock/issues/456)` not just `#456`
- For cross-repo references, always include org/repo in the link text
- This ensures all references are clickable in rendered markdown

Examples:
- Good: `[TheRock#2706](https://github.com/ROCm/TheRock/pull/2706)`
- Good: `[rccl#2128](https://github.com/ROCm/rccl/pull/2128)`
- Bad: `#2706` or `PR #2706`

## Tracked Investigations

PRs that receive a detailed investigation (`/detail`) are tracked until resolved.

### How Tracking Works

1. **Investigation reports** are stored in `reports/YYYY-MM-DD/` subdirectories
2. **Morning briefings** scan for existing investigation reports and check PR status
3. **Follow-up continues** until the PR is merged, closed, or explicitly dismissed

### Follow-up Criteria

For each tracked PR, the morning brief checks:
- Has the PR been merged or closed? → Remove from tracking
- Has the author responded to flagged concerns? → Update status
- Have reviewers been assigned? → Update status
- Has CI status changed? → Note any improvement or regression
- Is the PR still stale? → Escalate if no progress

### Dismissing Tracked PRs

To stop tracking a PR before it's resolved:
1. Add a note to the investigation report: `**DISMISSED**: [reason]`
2. Or delete the investigation report file

## Notes

- Reports are stored in `reports/YYYY-MM-DD.md` format
- Investigation details stored in `reports/YYYY-MM-DD/` subdirectories
- The briefing commands will look at the most recent report for context carryover
- GitHub CLI (`gh`) is used for all API access
