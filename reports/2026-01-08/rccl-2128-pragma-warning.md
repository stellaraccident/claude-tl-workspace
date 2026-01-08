# Investigation: [rccl#2128](https://github.com/ROCm/rccl/pull/2128) - Use #pragma message Instead of #warning

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [rccl#2128](https://github.com/ROCm/rccl/pull/2128)

## Summary

Simple 1-line fix, has reviewers assigned (@jrmadsen, @alex-breslow-amd), waiting for review. CI failures are flaky multi-node tests affecting all rccl PRs, not this PR specifically.

## Flaky CI Analysis

- **CI Status:** FAILING
- **Flaky CI suspected:** YES
- **Evidence:** gfx950 multi-node test failing on this and multiple other rccl PRs ([rccl#2129](https://github.com/ROCm/rccl/pull/2129), [rccl#2131](https://github.com/ROCm/rccl/pull/2131), [rccl#2133](https://github.com/ROCm/rccl/pull/2133))
- **Impact:** May cause reviewers to hesitate approving

### Failing Checks
| Check | Status | Also failing on |
|-------|--------|-----------------|
| gfx950 multi-node test | FAIL | [rccl#2129](https://github.com/ROCm/rccl/pull/2129), [rccl#2131](https://github.com/ROCm/rccl/pull/2131), [rccl#2133](https://github.com/ROCm/rccl/pull/2133) |

### Recommendation
This is a **1-line pragma change** - the multi-node test failure is unrelated. Reviewers should approve based on code review, not wait for flaky CI.

## Background

Changes `#warning` to `#pragma message` to support compilation with warnings-as-errors. This was originally added in [rccl#2068](https://github.com/ROCm/rccl/pull/2068).

- **Author:** @MythreyaK (Mythreya Kuricheti)
- **Changed files:** 1 (+1/-1)
- **Opened:** 2026-01-07
- **Last activity:** 2026-01-08

## Findings

### The Change

Single line change in one file. Very low risk.

### Review Status

**Requested reviewers:** @jrmadsen, @alex-breslow-amd

Reviewers are assigned - just waiting for them to approve.

### CI Status

gfx950 multi-node test failing - same failure pattern as other rccl PRs. This is a known flaky test issue, not related to this PR.

## Recommendation

**No TL action needed** - reviewers assigned, simple change, just needs them to click approve. Could ping reviewers if urgent.

---
*Investigation by Claude Code - 2026-01-08*
