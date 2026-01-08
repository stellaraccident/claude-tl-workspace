# Investigation: [TheRock#2721](https://github.com/ROCm/TheRock/pull/2721) - rocBLAS & RCCL Benchmark Tests

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [TheRock#2721](https://github.com/ROCm/TheRock/pull/2721)

## Summary

PR has **active review engagement**

## Flaky CI Analysis

- **CI Status:** Not blocking
- **Flaky CI suspected:** No
- **Impact:** None

This PR's timeline is driven by **review iteration**, not CI issues.

## Details

14 review comments from 3 reviewers, and author has been responsive (last activity Jan 4). Not actually stale - just needs re-review after author addressed feedback. The delay is normal review iteration, not neglect.

## Background

Adds benchmark support for rocBLAS and RCCL to TheRock CI. This expands benchmark coverage to include BLAS operations and multi-GPU communication workloads.

- **Author:** @lajagapp (Lenine Ajagappane)
- **Changed files:** 9 (+1290/-42)
- **Opened:** 2025-12-30
- **Last activity:** 2026-01-04

## Findings

### Review Activity

| Reviewer | Feedback |
|----------|----------|
| @marbre | Concerns about running as root, MPI installation in benchmark script |
| @jayhawk-commits | Suggested patterns from amdsmi for elevated permissions |
| @geomin12 | Code style (full flag names), scope creep (cleanup in separate PR) |

### Author Responses (Jan 4)

- Removed cleanup changes to separate PR
- Updated to full flag names for readability
- Scoped RCCL artifact downloads to only required artifacts

### Status

This PR is in **active review iteration**. The author has addressed feedback and it's waiting for reviewers to re-check.

## Recommendation

**No TL intervention needed** - normal review process is working. If you want to accelerate, ping reviewers (@marbre, @geomin12) to do another pass.

---
*Investigation by Claude Code - 2026-01-08*
