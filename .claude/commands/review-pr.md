---
description: Gather context for reviewing a PR
allowed-tools: Bash, Read, WebFetch, WebSearch, Task
---

# Review PR

Gather context and assist with reviewing a PR.

**Argument:** `{{arg1}}`

## Instructions

### 1. Parse the PR Reference

The argument can be:
- `TheRock#2839` or `#2839` (assumes TheRock)
- `ROCm/rccl#123`
- Full URL: `https://github.com/ROCm/TheRock/pull/2839`

Extract the repo and PR number.

### 2. Gather PR Context

Fetch all relevant information:

```bash
# PR metadata
gh pr view --repo ROCm/REPO NUMBER --json number,title,body,author,createdAt,updatedAt,state,reviewDecision,reviews,labels,files

# Diff summary
gh pr diff --repo ROCm/REPO NUMBER --stat

# Existing review comments
gh api repos/ROCm/REPO/pulls/NUMBER/comments --jq '.[].body' | head -20

# CI status
gh pr view --repo ROCm/REPO NUMBER --json statusCheckRollup --jq '.statusCheckRollup[] | select(.conclusion != "SUCCESS") | {name: .name, conclusion: .conclusion}'
```

### 3. Present Summary

Provide a structured review summary:

```markdown
## PR Overview

**Title:** [title]
**Author:** @username
**Age:** N days
**Files changed:** N files (+X/-Y lines)
**CI Status:** passing/failing

## What This PR Does

[2-3 sentence summary based on description and diff]

## Files Changed

[List key files with brief description of changes]

## Review Status

- Reviewers: [list]
- Review decision: [APPROVED/CHANGES_REQUESTED/PENDING]
- Existing comments: [summary of discussion]

## Areas to Check

[Flag any areas that might need special attention:]
- [ ] Security implications?
- [ ] Test coverage?
- [ ] Breaking changes?
- [ ] Documentation needed?
```

### 4. Identify Research Needs

If the PR touches unfamiliar domains, offer to research:
- "This touches SELinux configuration - would you like me to research the `,z` mount option?"
- "This modifies CMake build logic - want me to check if this pattern is correct?"

Use WebSearch or WebFetch if the user wants research.

### 5. Offer to Assist

After presenting context, offer:
- "Want me to draft review comments?"
- "Should I check for specific issues (security, correctness, style)?"
- "Ready to post a comment when you've drafted one"

## Using the Comment Script

When posting comments, use the script:

```bash
# Top-level comment
python3 ~/claude-tl-workspace/scripts/post_pr_comment.py ROCm/REPO NUMBER "Comment body"

# Line-anchored comment
python3 ~/claude-tl-workspace/scripts/post_pr_comment.py ROCm/REPO NUMBER "Comment" --file path/to/file.txt --line 42

# Always review with user first!
python3 ~/claude-tl-workspace/scripts/post_pr_comment.py ROCm/REPO NUMBER "Comment" --dry-run
```

## Important Notes

- Always show draft comments to user before posting
- All posted comments automatically include Claude attribution
- Focus on gathering context first, then assist with analysis
- Don't overwhelm with information - present what's relevant
