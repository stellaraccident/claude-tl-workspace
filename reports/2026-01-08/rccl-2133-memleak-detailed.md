# Investigation: [rccl#2133](https://github.com/ROCm/rccl/pull/2133) - 8 Bytes Memory Leak Fix

**Date:** 2026-01-08
**Type:** PR Investigation (Detailed)
**Reference:** [rccl#2133](https://github.com/ROCm/rccl/pull/2133)

## Summary

Simple memory leak fix with a **correctness concern raised by reviewer**. The `static __thread` approach may cause issues with multiple comms in the same thread. Author needs to respond to feedback. CI failures are systemic (identical to other PRs), not caused by this change.

## Flaky CI Analysis

- **CI Status:** FAILING (6 failures)
- **Flaky CI suspected:** YES
- **Evidence:** Identical failures on [rccl#2128](https://github.com/ROCm/rccl/pull/2128) (6 failures), [rccl#2122](https://github.com/ROCm/rccl/pull/2122) (6 failures)
- **Impact:** May cause reviewers to hesitate, but failures are unrelated to this 2-line change

### Failing Checks (identical across multiple PRs)

| Check | Also failing on |
|-------|-----------------|
| TheRock CI Linux (gfx94X-dcgpu) / Test single-node | [#2128](https://github.com/ROCm/rccl/pull/2128), [#2122](https://github.com/ROCm/rccl/pull/2122) |
| TheRock CI Linux (gfx950-dcgpu) / Test multi-node | [#2128](https://github.com/ROCm/rccl/pull/2128), [#2122](https://github.com/ROCm/rccl/pull/2122) |
| rccl (rocprofiler_sdk_build_ubuntu2204_gfx90a) | [#2128](https://github.com/ROCm/rccl/pull/2128), [#2122](https://github.com/ROCm/rccl/pull/2122) |
| rccl (rocprofiler_sdk_build_ubuntu2204_gfx942) | [#2128](https://github.com/ROCm/rccl/pull/2128), [#2122](https://github.com/ROCm/rccl/pull/2122) |

**Conclusion:** CI failures are systemic infrastructure issues, not caused by this PR.

## Quality Analysis

### Test Strategy
- **Tests included:** No
- **Assessment:** INSUFFICIENT
- **Details:** This is a memory leak fix but no memory leak detection test is added. The code path is exercised by general RCCL tests, but there's no specific regression test for this leak.

### Regression Guards
- **Applicable:** YES - this is a defect fix (memory leak)
- **Guards present:** NO
- **Details:** No test added that would detect if this leak regresses. A memory sanitizer run or leak detection test would be appropriate.
- **CONCERN:** Without a regression test, this leak could be reintroduced in future refactoring.

### PR Description Accuracy
- **Description matches code:** YES
- **Scope creep:** None detected
- **Why explained:** YES - explains malloc+free is costly and causes leaks

### Code Taste

- **Scoped concerns:** GOOD - single focused change
- **Does what it says:** CONCERN - see reviewer feedback below
- **Appropriate size:** GOOD - 2 lines changed
- **Clean boundaries:** GOOD

**However**, there's a correctness concern with the implementation:

### The Change

```diff
-  char* archName;
+  static __thread char archName[GCN_ARCH_NAME_LEN];
   ...
-  archName = (char*)malloc(strlen(devProp.gcnArchName) + 1);
-  strcpy(archName, devProp.gcnArchName);
+  snprintf(archName, GCN_ARCH_NAME_LEN, "%s", devProp.gcnArchName);
```

### Reviewer Concern (Valid)

@atulkulk [raised a correctness issue](https://github.com/ROCm/rccl/pull/2133#discussion_r2128953147):

> "I would suggest to use just `char archName[GCN_ARCH_NAME_LEN];` instead of adding `static __thread` to avoid shared buffer concern if there are multiple comms defined within the same thread. Also, in very rare case, what if the multiple comm are defined with different archs? It will overwrite the sa[me buffer]"

**This is a valid concern.** Using `static __thread` means:
1. The buffer persists across function calls in the same thread
2. If multiple comms are initialized in sequence on the same thread, they share the buffer
3. Could cause subtle bugs if `archName` is used after subsequent comm initialization

**Simpler fix:** Just use stack allocation `char archName[GCN_ARCH_NAME_LEN];` - no static, no thread_local.

### Review Adequacy
- **Reviewers engaged:** 1 (@atulkulk)
- **Review depth:** SUBSTANTIVE - caught a real correctness issue
- **Author responsive:** NO - hasn't responded to feedback yet
- **Reviewer assignment:** NO_REVIEWER - no reviewers formally assigned
- **Assessment:** REVIEW FOUND ISSUE - author needs to respond

## Background

Fixes an 8-byte memory leak in `ncclCommInitRankFunc()` where `archName` was malloc'd but never freed.

- **Author:** @PJAvinash
- **Changed files:** 1 (`src/init.cc`)
- **Lines changed:** +2 / -3
- **Opened:** 2026-01-08

## Stakeholders

- **Author:** @PJAvinash
- **Reviewer:** @atulkulk (commented, raised valid concern)
- **Requested reviewers:** None assigned (NO_REVIEWER)

## Recommendation

1. **Author should respond** to @atulkulk's feedback about removing `static __thread`
2. **Assign reviewers** - currently NO_REVIEWER state
3. **Consider adding a regression test** - memory leak fixes should have tests
4. **CI failures are not blocking** - they're systemic, not caused by this change

## Next Steps

- [ ] Author responds to review feedback about `static __thread`
- [ ] Assign formal reviewers
- [ ] Consider simpler fix: `char archName[GCN_ARCH_NAME_LEN];` (stack allocation)
- [ ] Optionally add memory leak regression test

---
*Investigation by Claude Code - 2026-01-08*
