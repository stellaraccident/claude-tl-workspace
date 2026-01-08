# Investigation: [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) - Start running hip-tests

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706)

## Summary

[TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) has been open for 15 days with **zero engagement**

## Flaky CI Analysis

- **CI Status:** Unknown (no CI runs - PR has had no activity)
- **Flaky CI suspected:** N/A
- **Impact:** None - PR is stalled due to lack of review, not CI

This PR's delay is **not CI-related** - it's purely lack of reviewer engagement.

## Details

[TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) has been open for 15 days with **zero engagement** - no reviewers assigned, no comments, no reviews. However, there's a related older PR ([TheRock#2001](https://github.com/ROCm/TheRock/pull/2001)) from the same author that appears to be the main effort and was updated more recently. This PR may be superseded or should be consolidated.

## Background

The goal is to enable running hip-tests in TheRock CI. Currently TheRock builds hip-tests but doesn't execute them. This is important testing infrastructure for validating HIP functionality.

**Author:** @cjatin (Jatin Chaudhary)
**Co-author mentioned:** @agunashe

## Findings

### PR Details

| Field | Value |
|-------|-------|
| Opened | 2025-12-24 |
| Last Updated | 2025-12-24 (never updated) |
| Changed Files | 4 |
| Additions/Deletions | +116 / -17 |
| Reviews | 0 |
| Comments | 0 |
| Requested Reviewers | None assigned |

### Files Changed

1. `build_tools/github_actions/fetch_test_configurations.py`
2. `build_tools/github_actions/test_executable_scripts/test_hiptests.py`
3. `core/CMakeLists.txt`
4. `core/artifact-core-hiptests_win.toml`

### Related PR: [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001)

There's an older PR from the same author:

| PR | Title | Opened | Last Updated |
|----|-------|--------|--------------|
| [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001) | Enable hip-tests on TheRock | 2025-11-03 | 2026-01-07 |
| [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) | Start running hip-tests on TheRock | 2025-12-24 | 2025-12-24 |

[TheRock#2001](https://github.com/ROCm/TheRock/pull/2001) was updated just yesterday (Jan 7), suggesting it's the active effort. It also references [issue #1354](https://github.com/ROCm/TheRock/issues/1354) which provides more context.

### Root Cause of Stall

1. **No reviewers assigned** - The PR was opened without requesting reviewers
2. **Possible duplicate** - May be superseded by [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001)
3. **Holiday timing** - Opened Dec 24, likely lost in holiday period

## Stakeholders

- **Author:** @cjatin (Jatin Chaudhary)
- **Co-author:** @agunashe
- **Related issue:** [TheRock#1354](https://github.com/ROCm/TheRock/issues/1354)
- **Affected area:** CI/Testing infrastructure

## Recommendation

**Clarify with author which PR is the active one:**

1. If [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001) is the main effort → Close [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) as superseded
2. If [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) is a simplified/alternative approach → Assign reviewers and prioritize
3. If they're complementary → Consolidate into one PR

Either way, hip-tests execution in CI is valuable infrastructure that should be prioritized.

## Next Steps

- [x] Ping @cjatin to clarify relationship between [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) and [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001)
- [ ] If [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) is active, assign reviewers (CI/testing team)
- [ ] If superseded, close with comment pointing to [TheRock#2001](https://github.com/ROCm/TheRock/pull/2001)
- [ ] Track [issue #1354](https://github.com/ROCm/TheRock/issues/1354) for overall hip-tests enablement progress

## Actions Taken

- **2026-01-08**: Commented on both PRs asking author to consolidate
  - [TheRock#2706 comment](https://github.com/ROCm/TheRock/pull/2706#issuecomment-3725126230)
  - [TheRock#2001 comment](https://github.com/ROCm/TheRock/pull/2001#issuecomment-3725126648)

---
*Investigation by Claude Code - 2026-01-08*
