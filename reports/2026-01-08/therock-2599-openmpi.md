# Investigation: [TheRock#2599](https://github.com/ROCm/TheRock/pull/2599) - Vendoring OpenMPI

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [TheRock#2599](https://github.com/ROCm/TheRock/pull/2599)

## Summary

PR is **blocked on infrastructure**

## Flaky CI Analysis

- **CI Status:** N/A (blocked before CI relevant)
- **Flaky CI suspected:** No
- **Impact:** None

This PR is blocked on **infrastructure setup** (OpenMPI mirror), not CI.

## Details

Needs an OpenMPI mirror with submodules set up. Author acknowledged this in the only comment. No reviewers assigned, no review activity. This needs a TL decision on whether OpenMPI vendoring is a priority.

## Background

Adds OpenMPI as an MPI implementation within TheRock, addressing [issue #1284](https://github.com/ROCm/TheRock/issues/1284).

- **Author:** @umarinkovic (Uros Marinkovic)
- **Changed files:** 6 (+163/-1)
- **Opened:** 2025-12-17
- **Last activity:** 2025-12-17 (22 days ago)

## Findings

### Blocking Issue

From author's comment:
> "Creating this as a regular PR because it looks pretty ready to me apart from lacking a mirror of OpenMPI with all its submodules, which will have to be handled from your side."

The PR is code-complete but requires infrastructure setup (OpenMPI mirror) before it can be merged.

### No Engagement

- No reviewers assigned
- No review comments
- No feedback on whether this is wanted/prioritized

## Recommendation

**TL decision needed:**

1. **If OpenMPI vendoring is a priority:** Assign someone to set up the OpenMPI mirror and assign reviewers
2. **If not a priority:** Comment explaining timeline/priority, suggest converting to draft
3. **If out of scope:** Close with explanation

The author did the work but needs infrastructure support and direction.

## Actions Taken

- **2026-01-08**: Commented asking about design review need and offered f2f meeting
  - [Comment](https://github.com/ROCm/TheRock/pull/2599#issuecomment-3725162187)

---
*Investigation by Claude Code - 2026-01-08*
