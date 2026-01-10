---
description: Generate comprehensive morning briefing on PR status across ROCm repos
allowed-tools: Bash, Read, Glob, Grep, WebFetch, Write, TodoWrite
---

# Morning Briefing

Generate a comprehensive daily briefing on PR status across ROCm repositories.

## Instructions

### 1. Load Context

First, check for the most recent report in `reports/` to carry over context:

```bash
ls -t ~/claude-tl-workspace/reports/*.md 2>/dev/null | head -1
```

If a recent report exists, read it to understand:
- PRs that were flagged previously
- Ongoing issues or blockers
- Items that needed follow-up

### 1b. Check Tracked Investigations

**IMPORTANT: Follow up on all previously investigated PRs until resolved.**

Scan for existing investigation reports:

```bash
find ~/claude-tl-workspace/reports -name "*.md" -path "*/2*/*" | grep -v "^$"
```

For each investigation report found:
1. Parse the PR reference from the filename (e.g., `rccl-2133-memleak.md` → rccl#2133)
2. Check if report contains `**DISMISSED**:` - if so, skip it
3. Fetch current PR status: `gh pr view --repo ROCm/[repo] [number] --json state,mergedAt,closedAt,reviews,comments`
4. Compare to findings in original investigation:
   - Has author responded to flagged concerns?
   - Have reviewers been assigned?
   - Has CI status improved?
   - Any new review comments?

Include a **Tracked Investigations Update** section in the briefing for any PRs still open.

### 2. Fetch PR Data

For each priority-1 repo (TheRock, rocm-systems, rocm-libraries, rccl), use a **two-phase query** to avoid timeouts:

**Phase 1: Get basic PR data (fast, reliable)**
```bash
gh pr list --repo ROCm/TheRock --state open --json number,title,author,createdAt,updatedAt,reviewDecision,labels,isDraft,reviewRequests --limit 100
```

**Phase 2: For PRs needing CI analysis, query individually**
```bash
# Only fetch statusCheckRollup for specific PRs (e.g., approved PRs, stale PRs)
gh pr view --repo ROCm/TheRock NUMBER --json statusCheckRollup
```

**Why two phases?** Bulk queries with `statusCheckRollup` cause HTTP 504 Gateway Timeout errors on repos with many open PRs.

Repeat for: `ROCm/rocm-systems`, `ROCm/rocm-libraries`, `ROCm/rccl`

For priority-2 repos, do a lighter scan (just counts and anything flagged).

### 3. Identify Flaky CI Patterns

**IMPORTANT: Always check for flaky CI as a top-level concern.**

Look for patterns indicating flaky tests are causing delays:
- Same test failing across multiple unrelated PRs
- Tests that pass on retry without code changes
- Multi-node/distributed tests failing intermittently
- Infrastructure timeouts or resource errors
- Tests that were passing on main but fail on PRs

For each flaky pattern found:
- Note which PRs are affected
- Identify the specific test/check
- Check if there's a known issue or recent regression
- Flag if it's blocking merges

### 4. Categorize Each PR

For each PR, determine its category:

**New** (opened in last 24 hours):
- `createdAt` within last 24 hours

**Needs TL Attention** (flag these prominently):
- Stale: `updatedAt` > 3 days ago with no review decision
- Failing CI: `statusCheckRollup` has failures AND no recent activity
- External contributor: author is not in ROCm org (check with `gh api`)
- Critical path: touches files in `critical_paths` from repos.toml
- Blocking: has "blocking" label or comments indicating blocking

**Pending Review**:
- Has `reviewRequests` pending
- No `reviewDecision` yet

**Active**:
- Recent activity (updated in last 24 hours)
- Has ongoing review comments

**Ready to Merge**:
- `reviewDecision` = APPROVED
- CI passing
- Not draft

### 4. Generate Briefing

Output format:

```markdown
# Morning Briefing - [DATE]

## Summary
- X PRs need TL attention
- Y PRs pending review
- Z PRs ready to merge
- CI status: [healthy/issues]
- Flaky CI impact: [N PRs potentially blocked by flaky tests]

## Flaky CI Impact

**This section is always included - even if no flaky CI detected, state that.**

### Identified Flaky Patterns

| Test/Check | Repos Affected | PRs Blocked | Known Issue? |
|------------|----------------|-------------|--------------|
| [test name] | TheRock, rccl | #123, #456 | [link or "investigating"] |

### PRs Potentially Blocked by Flaky CI

List PRs where CI failure appears unrelated to the PR's changes:
- PR #NNN: [test] failing, same failure on N other PRs
- PR #NNN: [test] passed on retry, likely flaky

### Recommendation

[Action needed: disable test, investigate, or mark known flaky]

## Needs TL Attention

### [Repo Name]

#### PR #NNN: Title
- **Author**: @username (external/internal)
- **Age**: N days
- **Issue**: [stale/failing CI/blocking/critical path]
- **Action needed**: [specific recommendation]

[repeat for each]

## Review Bottlenecks

[List who is waiting on who - see /review-status for details]

## CI Status

[Quick summary - see /ci-health for details]

## Ready to Merge

[List PRs that just need someone to click merge]

## Tracked Investigations Update

**PRs under detailed investigation - followed until resolved.**

| PR | Original Issue | Current Status | Update |
|----|----------------|----------------|--------|
| [rccl#2133](link) | Correctness concern re: static __thread | OPEN | Author still hasn't responded |
| [TheRock#2706](link) | Stale 15 days | MERGED | ✅ Resolved |

### Details

For each tracked PR still open:
- **[repo#number]**: [title]
  - **Original concern**: [what was flagged]
  - **Update**: [what changed since investigation]
  - **Action needed**: [next step or "waiting on author"]

## Context from Yesterday

[Any carryover items from previous report]
```

### 5. Save Report

After generating, ask if user wants to save to `reports/YYYY-MM-DD.md`.

## Notes

- Be thorough but concise - this is for a TL who needs to quickly understand the landscape
- Highlight blockers and urgent items first
- Include direct links to PRs
- If a PR was flagged yesterday and is still an issue, note that it's recurring
