---
description: Deep investigation of a PR, CI issue, or topic - saves to reports/DATE/
allowed-tools: Bash, Read, Write, Glob, Grep, WebFetch, Task
---

# Detailed Investigation

Perform a deep-dive investigation and save findings to `reports/YYYY-MM-DD/`.

**Argument:** `{{arg1}}`

## Instructions

### 1. Parse the Argument

The argument can be:
- **PR reference**: `TheRock#2706`, `rocm-systems#2515`, `#2706` (assumes TheRock)
- **Topic**: `ci-failures`, `stale-prs`, `external-contributors`, `dependabot`
- **Custom topic**: Any descriptive slug like `rccl-multinode-flaky`

### 2. Create Investigation Directory

```bash
mkdir -p ~/claude-tl-workspace/reports/$(date +%Y-%m-%d)
```

### 3. Investigate Based on Type

#### For PR Investigation

**Always include Flaky CI Analysis** - check if CI failures are PR-specific or systemic.

Fetch comprehensive PR data:

```bash
# Get full PR details
gh pr view ROCm/REPO#NUMBER --json number,title,body,author,createdAt,updatedAt,state,reviewDecision,reviews,comments,commits,files,labels,milestone,statusCheckRollup

# Get PR diff summary
gh pr diff ROCm/REPO#NUMBER --stat

# Get review comments
gh api repos/ROCm/REPO/pulls/NUMBER/comments

# Get CI run details if failing
gh run list --repo ROCm/REPO --branch BRANCH --limit 5 --json name,status,conclusion,url
```

Analyze:
- **What does this PR do?** (summarize the changes)
- **Why is it stale/blocked?** (no reviewers? CI failing? waiting on feedback?)
- **Who are the stakeholders?** (author, requested reviewers, commenters)
- **What's the CI status?** (passing/failing, which checks)
- **Is it part of a larger effort?** (check for related PRs, RFC references)
- **Recommendation**: What should happen next?

### 3b. Quality Analysis (Required for PRs)

For every PR investigation, analyze these quality dimensions:

#### 1. Test Strategy
- Does the PR include tests for the changes?
- If not, is there a justification (e.g., infra-only change, covered by existing tests)?
- Are the tests sufficient for the scope of the change?
- For new features: Are there unit tests? Integration tests?
- For bug fixes: Is there a regression test that would have caught this?

#### 2. Regression Guards (for defect fixes)
- If this fixes a bug, what guards prevent it from regressing?
- Is there a new test that reproduces the original issue?
- Are there assertions or compile-time checks added?
- If no guards: FLAG THIS as a concern

#### 3. PR Description Accuracy
- Read the actual diff (use `gh api repos/ROCm/REPO/pulls/NUMBER` and check files)
- Does the PR description accurately describe what the code does?
- Are there undocumented changes (scope creep)?
- Is the "why" explained, not just the "what"?

#### 4. Code Taste
Evaluate whether the PR demonstrates good engineering:
- **Scoped concerns**: Does it do one thing well, or is it a grab-bag?
- **Does what it says**: Title and description match implementation?
- **Appropriate size**: Is it reviewable? Should it be split?
- **Clean boundaries**: Does it respect existing abstractions?
- **No unnecessary changes**: Are there drive-by refactors or formatting changes?

#### 5. Review Adequacy
Check if the PR has received appropriate review attention:
- How many reviewers have engaged?
- Are the review comments substantive or just nits?
- Has the author addressed feedback?
- For high-risk changes (security, core infra, APIs): Is there senior reviewer involvement?

**IF REVIEW IS INADEQUATE** (no substantive review on a non-trivial PR):
- Use the Task tool to spawn a subagent for detailed security and correctness review
- Subagent should:
  - Check for common security issues (injection, auth bypass, data exposure)
  - Check for correctness issues (race conditions, null derefs, resource leaks)
  - Check for API contract violations
  - Report findings in the investigation

```
# Example: Spawn security/correctness review subagent
Task(
  subagent_type="Explore",
  prompt="Review PR ROCm/REPO#NUMBER for security and correctness issues.
         Fetch the diff and analyze for: injection vulnerabilities,
         authentication/authorization issues, race conditions, resource leaks,
         null pointer risks, and API contract violations.
         Return a structured list of concerns or 'No issues found'."
)
```

#### For CI Investigation

```bash
# Get recent workflow runs
gh run list --repo ROCm/REPO --limit 20 --json name,status,conclusion,headBranch,createdAt,url

# Get specific run details
gh run view RUN_ID --repo ROCm/REPO --json jobs

# Check workflow file
cat /develop/therock/.github/workflows/WORKFLOW.yml
```

Analyze:
- **What's failing?** (which jobs, which tests)
- **Is it flaky or consistent?**
- **When did it start failing?**
- **Is it infrastructure or code?**
- **Which PRs are affected?**

#### For Topic Investigation

Gather all relevant PRs and data for the topic, then synthesize.

### 4. Write Investigation Report

**Filename Convention for PR Investigations:**
- Format: `{repo}-{number}-{slug}.md`
- Examples: `rccl-2133-memleak.md`, `therock-2706-hip-tests.md`
- The `{repo}-{number}` prefix enables automated tracking in morning briefs

Save to: `~/claude-tl-workspace/reports/YYYY-MM-DD/{repo}-{number}-{slug}.md`

Format:
```markdown
# Investigation: [TITLE]

**Date:** YYYY-MM-DD
**Type:** PR / CI / Topic
**Reference:** [link to PR or relevant resource]

## Summary

[2-3 sentence summary of findings]

## Flaky CI Analysis

**Always include this section.**

- CI Status: [passing/failing/mixed]
- Flaky CI suspected: [yes/no]
- Evidence: [same failures on other PRs / passed on retry / known flaky test]
- Impact: [blocking merge / causing confusion / none]

If flaky CI is suspected, list:
- Which checks are failing
- Other PRs with same failure
- Whether this is blocking the PR

## Background

[Context - what is this PR/issue about, why does it matter]

## Quality Analysis

### Test Strategy
- **Tests included:** [yes/no/partial]
- **Assessment:** [adequate/insufficient/N/A]
- **Details:** [What tests exist? What's missing?]

### Regression Guards
- **Applicable:** [yes - this is a defect fix / no - new feature or refactor]
- **Guards present:** [yes/no/partial]
- **Details:** [What prevents regression? If none, flag concern]

### PR Description Accuracy
- **Description matches code:** [yes/no/partial]
- **Scope creep:** [none detected / found: ...]
- **Why explained:** [yes/no]

### Code Taste
- **Scoped concerns:** [GOOD/CONCERN - reason]
- **Does what it says:** [GOOD/CONCERN - reason]
- **Appropriate size:** [GOOD/CONCERN - should split?]
- **Clean boundaries:** [GOOD/CONCERN - reason]

### Review Adequacy
- **Reviewers engaged:** [N reviewers, names]
- **Review depth:** [substantive/superficial/none]
- **Author responsive:** [yes/no]
- **Assessment:** [ADEQUATE / NEEDS MORE REVIEW]

[If review inadequate, include subagent security/correctness findings here]

## Findings

### [Section 1]
[Details...]

### [Section 2]
[Details...]

## Timeline

- YYYY-MM-DD: [event]
- YYYY-MM-DD: [event]

## Stakeholders

- **Author/Owner:** @username
- **Reviewers:** @reviewer1, @reviewer2
- **Affected teams:** [if applicable]

## Recommendation

[Specific, actionable recommendation]

## Next Steps

- [ ] Action item 1
- [ ] Action item 2

---
*Investigation by Claude Code - $(date +%Y-%m-%d)*
```

### 5. Assign Reviewers (If Needed)

If the PR has no reviewers assigned and needs triage:

```bash
# Use the REST API (gh pr edit --add-reviewer fails with GraphQL errors)
gh api repos/ROCm/REPO/pulls/NUMBER/requested_reviewers \
  -f "reviewers[]=USERNAME" \
  --method POST
```

For PRs needing visibility, assign `@amd-shiraz` as reviewer of last resort.

### 6. Update Daily Report (Optional)

If a daily report exists for today, offer to add a link to this investigation in the appropriate section.

### 7. Return Summary

Output a brief summary to the user:
- What was investigated
- Key finding
- Path to full report
- Recommended action

## Examples

```
/detail TheRock#2706
```
→ Investigates PR #2706, saves to `reports/2026-01-08/therock-2706-hip-tests.md`

```
/detail ci-gfx1151
```
→ Investigates gfx1151 CI failures, saves to `reports/2026-01-08/ci-gfx1151.md`

```
/detail external-contributors
```
→ Reviews all external contributor PRs, saves to `reports/2026-01-08/external-contributors.md`
