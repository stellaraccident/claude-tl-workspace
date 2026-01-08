# Investigation: [TheRock#2590](https://github.com/ROCm/TheRock/pull/2590) - torchcodec

**Date:** 2026-01-08
**Type:** PR Investigation
**Reference:** [TheRock#2590](https://github.com/ROCm/TheRock/pull/2590)

## Summary

@lamikr has been waiting 23 days for review.

## Flaky CI Analysis

- **CI Status:** Unknown (needs reviewer to trigger full CI)
- **Flaky CI suspected:** No
- **Impact:** None

This PR's delay is due to **lack of assigned reviewers**, not CI issues.

## Details

There IS active discussion - another contributor (@DevDotMathias) provided Windows build feedback, and author responded today (Jan 8). **No reviewers assigned** despite active work.

## Background

Adds torchcodec build support to PyTorch builds in TheRock. Torchcodec is a video decoding library for PyTorch.

- **Author:** @lamikr (Mika Laitio)
- **Changed files:** 5 (+432/-4)
- **Opened:** 2025-12-16
- **Last activity:** 2026-01-08 (today!)

## Findings

### Activity

| Date | Who | What |
|------|-----|------|
| Dec 16 | @lamikr | Opened PR |
| Jan 3 | @DevDotMathias | Tested Windows build, provided feedback |
| Jan 8 | @lamikr | Responded, discussing Linux-first approach |

### Technical Discussion

- @DevDotMathias successfully built on Windows with some cherry-picks
- Discussion about whether to split Linux/Windows into separate PRs
- pybind11 dependency considerations

### The Problem

- **No reviewers assigned** despite 23 days open
- Active contributors getting no official response

## Recommendation

**Assign reviewers.** Contributors should get prompt feedback. The PyTorch build team should review this.

## Actions Taken

- **2026-01-08**: Assigned @amd-shiraz as reviewer for visibility
  - [Comment](https://github.com/ROCm/TheRock/pull/2590#issuecomment-3725161286)

---
*Investigation by Claude Code - 2026-01-08*
