# Investigation: [rccl#2133](https://github.com/ROCm/rccl/pull/2133) - 8 Bytes Memory Leak Fix

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [rccl#2133](https://github.com/ROCm/rccl/pull/2133)

## Summary

Simple memory leak fix opened today. CI is failing but likely due to known flaky multi-node tests, not the PR itself. No reviewers assigned yet.

## Flaky CI Analysis

- **CI Status:** FAILING
- **Flaky CI suspected:** YES
- **Evidence:** Same gfx94X/gfx950 multi-node test failures appear on multiple unrelated rccl PRs ([rccl#2128](https://github.com/ROCm/rccl/pull/2128), [rccl#2131](https://github.com/ROCm/rccl/pull/2131), [rccl#2133](https://github.com/ROCm/rccl/pull/2133))
- **Impact:** Could block merge if reviewers wait for green CI

### Failing Checks
| Check | Status | Also failing on |
|-------|--------|-----------------|
| gfx94X single-node test | FAIL | [rccl#2128](https://github.com/ROCm/rccl/pull/2128), [rccl#2129](https://github.com/ROCm/rccl/pull/2129) |
| gfx950 multi-node test | FAIL | [rccl#2128](https://github.com/ROCm/rccl/pull/2128), [rccl#2129](https://github.com/ROCm/rccl/pull/2129), [rccl#2131](https://github.com/ROCm/rccl/pull/2131) |

### Recommendation
These appear to be **pre-existing flaky tests**, not caused by this PR's 2-line change. Reviewers should not block on these failures.

## Background

Fixes an 8-byte memory leak by replacing malloc+free with static thread-local storage.

- **Author:** @PJAvinash
- **Changed files:** 1 (+2/-3)
- **Opened:** 2026-01-08 (today)

## Findings

### The Change

Very minimal change:
- Removes malloc/free pattern
- Uses static thread-local storage instead
- Author notes: "This only fixes memory leaks from RCCL. There are some leaks appearing from amd comgr"

### CI Status

CI failing on:
- gfx94X single-node tests
- gfx950 multi-node tests

These are the same tests failing on other rccl PRs (e.g., [rccl#2128](https://github.com/ROCm/rccl/pull/2128), [rccl#2131](https://github.com/ROCm/rccl/pull/2131)), suggesting infrastructure/flaky test issues rather than PR-specific problems.

### No Reviewers

No reviewers assigned yet (just opened today).

## Recommendation

**Normal triage** - new PR, needs reviewers assigned. CI failures appear to be pre-existing flaky tests. Someone from rccl team should:
1. Verify CI failures are unrelated to this change
2. Assign appropriate reviewers

---
*Investigation by Claude Code - 2026-01-08*
