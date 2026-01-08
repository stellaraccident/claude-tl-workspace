---
description: CI status and health overview across ROCm repos
allowed-tools: Bash, Read, WebFetch, Write
---

# CI Health

Overview of CI status across ROCm repositories.

## Instructions

### 1. Check Recent Workflow Runs

For each priority repo, check recent workflow runs:

```bash
gh run list --repo ROCm/TheRock --limit 20 --json name,status,conclusion,createdAt,headBranch,event
```

### 2. Check PR CI Status

Get CI status for open PRs:

```bash
gh pr list --repo ROCm/TheRock --state open --json number,title,statusCheckRollup --limit 50
```

### 3. Identify Issues

Look for patterns:
- **Flaky tests**: Same workflow failing intermittently
- **Broken main**: Recent failures on main/develop branch
- **Systemic failures**: Same check failing across multiple PRs
- **Infrastructure issues**: Timeouts, resource errors, runner problems

### 4. Check Workflow Definitions

If issues found, optionally check workflow files:
- `/develop/therock/.github/workflows/`
- Note any recent changes that might correlate with failures

### 5. Generate Report

```markdown
# CI Health - [DATE]

## Overall Status

| Repo | Main Branch | PR CI | Issues |
|------|-------------|-------|--------|
| TheRock | passing/failing | X/Y passing | [notes] |
| rocm-systems | passing/failing | X/Y passing | [notes] |
| ... | ... | ... | ... |

## Active Issues

### Broken Main Branch
[List any repos where main/develop is failing]

### Flaky Tests
[List tests that are intermittently failing]

### Systemic Failures
[Checks failing across multiple PRs - likely infra or upstream issue]

### Infrastructure Issues
[Timeouts, runner problems, resource issues]

## PRs Blocked by CI

[List PRs that appear ready but are blocked by CI failures]

## Recent CI Changes

[Note any recent workflow changes that might be relevant]

## Recommendations

[Specific actions to address CI issues]
```

## Notes

- Focus on actionable information
- Distinguish between PR-specific failures and systemic issues
- If main branch is broken, that's top priority
- Track recurring issues across days (use previous reports for context)
