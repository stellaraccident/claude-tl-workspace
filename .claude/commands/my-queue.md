---
description: Show PRs awaiting your review
allowed-tools: Bash, Read
---

# My Review Queue

Show and manage your personal PR review queue.

## Instructions

### Default mode: Show queue

Run the queue script with JSON output:

```bash
~/claude-tl-workspace/scripts/my_queue.py --json
```

Parse the JSON and format with TWO SEPARATE SECTIONS:

**1. Direct Review Requests** (is_codeowner_review = false)
- Format as ASCII table with: Repo, PR#, Title, Author, Age, Other Reviewers
- Full clickable URLs
- Indicate which PRs could be pruned (have other reviewers)

**2. Codeowner Reviews** (is_codeowner_review = true)
- Same format but in separate section
- Label clearly as "Codeowner Reviews" (auto-assigned via CODEOWNERS)
- These are lower priority - assigned automatically when files in owned directories are changed

### Prune mode

If user requests pruning (via `prune` argument or explicitly):

```bash
# Dry run first to show what would be removed
~/claude-tl-workspace/scripts/my_queue.py --prune --dry-run

# Actually prune
~/claude-tl-workspace/scripts/my_queue.py --prune
```

## Optional Arguments

The user may provide arguments:

- **`--prune`** or **`prune`**: Remove self from PRs with other active reviewers
- **`--repo REPO`** or repo name: Filter to specific repo (e.g., `TheRock`)

Examples:
- `/my-queue` - show full queue
- `/my-queue TheRock` - show only TheRock PRs
- `/my-queue prune` - remove from PRs with other reviewers
