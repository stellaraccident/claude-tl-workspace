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
| `/detail <ref>` | Deep investigation of a PR or topic |
| `/gen-report` | Generate dated report in reports/ |
| `/my-queue` | Show personal PR review queue |
| `/review-pr <ref>` | Gather context for reviewing a specific PR |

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

## Utility Scripts

Scripts in `~/claude-tl-workspace/scripts/` for common operations:

### `my_queue.py` - Personal Review Queue

```bash
# Show queue as table
./scripts/my_queue.py

# Remove self from PRs with other active reviewers
./scripts/my_queue.py --prune

# Filter by repo
./scripts/my_queue.py --repo TheRock

# JSON output
./scripts/my_queue.py --json
```

### `manage_reviewers.py` - Reviewer Operations

```bash
# Add a reviewer
./scripts/manage_reviewers.py add ROCm/TheRock 2544 amd-shiraz

# Remove a reviewer
./scripts/manage_reviewers.py remove ROCm/TheRock 2544 stellaraccident

# List current reviewers
./scripts/manage_reviewers.py list ROCm/TheRock 2544

# Assign default reviewer to all unassigned PRs
./scripts/manage_reviewers.py assign-unassigned ROCm/TheRock amd-shiraz --dry-run
```

### `post_pr_comment.py` - Post PR Review Comments

```bash
# Line-anchored comment
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Comment" --file path/to/file.txt --line 42

# Multi-line range comment
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Comment" --file path.txt --line 45 --start-line 40

# Suggested change (GitHub suggestion block)
./scripts/post_pr_comment.py ROCm/TheRock 2839 "fixed code" --file path.txt --line 42 --suggestion

# Dry run
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Test" --dry-run
```

## GitHub CLI API Reference

### Commands That Work Reliably

| Task | Command |
|------|---------|
| Add reviewer to PR | `gh api repos/ROCm/REPO/pulls/NUMBER/requested_reviewers -f "reviewers[]=USERNAME" --method POST` |
| List PRs (lightweight) | `gh pr list --repo ROCm/REPO --json number,title,author,createdAt,updatedAt,reviewDecision,isDraft,reviewRequests` |
| View single PR with CI | `gh pr view --repo ROCm/REPO NUMBER --json statusCheckRollup` |
| Get PR failing checks | `gh pr view --repo ROCm/REPO NUMBER --json statusCheckRollup --jq '.statusCheckRollup[] \| select(.conclusion == "FAILURE") \| .name'` |
| List workflow names | `gh workflow list --repo ROCm/REPO` |
| Get PR review status | `gh pr view --repo ROCm/REPO NUMBER --json state,reviews,reviewRequests` |

### Commands to Avoid

| Command | Issue | Alternative |
|---------|-------|-------------|
| `gh pr list --json statusCheckRollup` (bulk) | HTTP 504 timeouts on large repos | Query individual PRs with `gh pr view` |
| `gh pr edit --add-reviewer` | GraphQL Projects (classic) deprecation error | Use `gh api` POST to `/requested_reviewers` |
| `gh ... --jq 'select(.x != ...)'` | Shell escaping issues with `!=` | Pipe to `jq` separately, or use positive conditions |
| `gh run list --workflow="NAME"` without verification | Workflow name might not exist | List workflows first with `gh workflow list` |

### Example: Two-Phase PR Query (Avoids Timeouts)

```bash
# Step 1: Get basic PR data (fast, no timeouts)
gh pr list --repo ROCm/TheRock --state open \
  --json number,title,author,createdAt,updatedAt,reviewDecision,isDraft,reviewRequests \
  --limit 100

# Step 2: For specific PRs needing CI status, query individually
gh pr view --repo ROCm/TheRock 2544 --json statusCheckRollup
```

### Example: Add Reviewer to PR

```bash
# This works (REST API)
gh api repos/ROCm/TheRock/pulls/2544/requested_reviewers \
  -f "reviewers[]=amd-shiraz" \
  --method POST

# This fails (GraphQL error)
gh pr edit --repo ROCm/TheRock 2544 --add-reviewer amd-shiraz
```

### Example: Post PR Review Comment

Use the `scripts/post_pr_comment.py` script to post review comments. It handles commit SHA lookup, JSON formatting, and attribution automatically.

**Line-anchored comment:**
```bash
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Your comment here" --file path/to/file.txt --line 42
```

**Top-level comment:**
```bash
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Your comment here"
```

**Comment from file (for longer comments):**
```bash
./scripts/post_pr_comment.py ROCm/TheRock 2839 --body-file comment.md --file path/to/file.txt --line 42
```

**Dry run (preview without posting):**
```bash
./scripts/post_pr_comment.py ROCm/TheRock 2839 "Test" --file foo.txt --line 10 --dry-run
```

**Options:**
- `--file` + `--line`: Anchor comment to specific file and line
- `--start-line`: Start line for multi-line range comments
- `--side`: `RIGHT` (default) for new code, `LEFT` for deleted code
- `--suggestion`: Wrap body in GitHub suggestion block
- `--body-file`: Read comment body from a file
- `--dry-run`: Show what would be posted without posting

**Notes:**
- Script automatically appends: `*Comment posted by Claude Code at reviewer's request*`
- **Always show the draft comment to the user for approval before posting**

<details>
<summary>Manual method (if script unavailable)</summary>

```bash
# Step 1: Get commit SHA
gh api repos/ROCm/REPO/pulls/NUMBER --jq '.head.sha'

# Step 2: Create JSON file
cat > /tmp/review.json << 'EOF'
{
  "event": "COMMENT",
  "commit_id": "COMMIT_SHA_HERE",
  "comments": [{"path": "file.txt", "line": 42, "side": "RIGHT", "body": "Comment"}]
}
EOF

# Step 3: Post
gh api repos/ROCm/REPO/pulls/NUMBER/reviews --method POST --input /tmp/review.json
```

- `--input` flag required; inline JSON with `-f` doesn't parse arrays correctly
</details>

## Notes

- Reports are stored in `reports/YYYY-MM-DD.md` format
- Investigation details stored in `reports/YYYY-MM-DD/` subdirectories
- The briefing commands will look at the most recent report for context carryover
- GitHub CLI (`gh`) is used for all API access
