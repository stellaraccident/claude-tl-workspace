---
description: Show who is waiting on who for PR reviews
allowed-tools: Bash, Read, Write
---

# Review Status

Show the current state of review dependencies - who is waiting on who.

## Instructions

### 1. Gather Review Data

For each priority repo, fetch PRs with review information:

```bash
gh pr list --repo ROCm/TheRock --state open --json number,title,author,reviewRequests,reviews,assignees --limit 100
```

Repeat for priority repos.

### 2. Build Dependency Map

For each PR, extract:
- **Author**: Who created the PR (waiting for review)
- **Requested reviewers**: Who has been asked to review
- **Reviewers who responded**: Who has already reviewed
- **Pending reviewers**: Requested but haven't reviewed yet

### 3. Generate Report

Output two views:

#### By Reviewer (Who has pending reviews)

```markdown
## Pending Reviews by Reviewer

### @reviewer1 (N pending)
- [ ] ROCm/TheRock#123 - "Title" by @author (waiting X days)
- [ ] ROCm/rocm-systems#456 - "Title" by @author (waiting Y days)

### @reviewer2 (N pending)
...
```

#### By Author (Who is blocked waiting)

```markdown
## Authors Waiting for Review

### @author1 (N PRs waiting)
- TheRock#123 - waiting on: @reviewer1, @reviewer2 (X days)
- rocm-systems#456 - waiting on: @reviewer3 (Y days)

### @author2 (N PRs waiting)
...
```

### 4. Highlight Bottlenecks

Flag situations like:
- Single reviewer with many pending reviews (overloaded)
- PRs waiting > 3 days for any review
- PRs where all requested reviewers are unavailable
- Cross-team dependencies (if detectable)

### 5. Output Format

```markdown
# Review Status - [DATE]

## Quick Stats
- X authors waiting for reviews
- Y reviewers with pending work
- Z PRs waiting > 3 days

## Bottlenecks

[Highlight overloaded reviewers or long-waiting PRs]

## By Reviewer

[List each reviewer and their pending reviews]

## By Author

[List each author and what they're waiting for]
```

## Notes

- Sort reviewers by number of pending reviews (most first)
- Sort authors by longest wait time (longest first)
- Include links to each PR
- This helps identify if someone is overloaded or if PRs are falling through cracks
