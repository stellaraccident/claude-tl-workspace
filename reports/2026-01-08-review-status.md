# Review Status - 2026-01-08

## Quick Stats

| Metric | Count |
|--------|-------|
| PRs waiting for review | 25+ |
| Reviewers with pending work | 15+ |
| PRs waiting > 3 days | 8 |
| PRs with NO_REVIEWER assigned | 5 |

## Critical: PRs with NO_REVIEWER (Need Triage)

These PRs have no reviewers assigned and need immediate attention:

| PR | Author | Age | Title |
|----|--------|-----|-------|
| [TheRock#2821](https://github.com/ROCm/TheRock/pull/2821) | @mgehre-amd | <1d | ROADMAP.md update - **Already approved, ready to merge** |
| [rccl#2133](https://github.com/ROCm/rccl/pull/2133) | @PJAvinash | <1d | 8 bytes mem leak fix |
| [rccl#2131](https://github.com/ROCm/rccl/pull/2131) | @Kapil-Shyam-Pawar | <1d | Cherry-pick UT fix - **Already approved** |
| [rccl#2130](https://github.com/ROCm/rccl/pull/2130) | dependabot | <1d | Bump urllib3 - **All checks passing** |
| [rccl#2127](https://github.com/ROCm/rccl/pull/2127) | dependabot | 2d | Bump pynacl - **All checks passing** |

## Bottlenecks

### Overloaded Reviewers

| Reviewer | Pending Reviews | Repos |
|----------|-----------------|-------|
| **@amd-shiraz** | 7 | TheRock |
| **@jayhawk-commits** | 4 | TheRock |
| **@HereThereBeDragons** | 4 | TheRock |
| **@marbre** | 3 | TheRock |

### Long-Waiting PRs (> 3 days)

| PR | Author | Waiting Since | Pending Reviewers |
|----|--------|---------------|-------------------|
| [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) | @cjatin | Dec 24 (15d) | @amd-shiraz |
| [TheRock#2705](https://github.com/ROCm/TheRock/pull/2705) | @sstamenk | Dec 24 (15d) | @amd-shiraz |
| [TheRock#2734](https://github.com/ROCm/TheRock/pull/2734) | @bsyrowik | Dec 30 (9d) | @amd-shiraz |
| [TheRock#2755](https://github.com/ROCm/TheRock/pull/2755) | @BradPepersAMD | Jan 4 (4d) | @amd-shiraz |
| [TheRock#2721](https://github.com/ROCm/TheRock/pull/2721) | @lajagapp | Dec 30 (9d) | @amd-aakash, @gkathirv, @kiranzangam, @jayhawk-commits |
| [rccl#2120](https://github.com/ROCm/rccl/pull/2120) | @karthikarum | Dec 29 (10d) | @mustafabar, @alexander-sannikov, @ddurnov |
| [rccl#2115](https://github.com/ROCm/rccl/pull/2115) | @doru1004 | Dec 20 (19d) | @hidekisaito, @lfmeadow |

---

## Pending Reviews by Reviewer

### @amd-shiraz (7 pending) - **BOTTLENECK**

| PR | Title | Author | Waiting Since |
|----|-------|--------|---------------|
| [TheRock#2819](https://github.com/ROCm/TheRock/pull/2819) | [CI] broaden cleanup processes | @amd-justchen | Jan 8 |
| [TheRock#2813](https://github.com/ROCm/TheRock/pull/2813) | Add origami to TheRock | @ibrahimw1 | Jan 7 |
| [TheRock#2772](https://github.com/ROCm/TheRock/pull/2772) | RFC for adding memory monitoring | @dezhiAmd | Jan 5 |
| [TheRock#2755](https://github.com/ROCm/TheRock/pull/2755) | Enable CK for MIOpen on gfx110x/120x | @BradPepersAMD | Jan 4 |
| [TheRock#2734](https://github.com/ROCm/TheRock/pull/2734) | Enable gfx1152/3 for rocWMMA | @bsyrowik | Dec 30 |
| [TheRock#2706](https://github.com/ROCm/TheRock/pull/2706) | Start running hip-tests on TheRock | @cjatin | Dec 24 |
| [TheRock#2705](https://github.com/ROCm/TheRock/pull/2705) | Cleanup PyTorch utils | @sstamenk | Dec 24 |

### @jayhawk-commits (4 pending)

| PR | Title | Author | Waiting Since |
|----|-------|--------|---------------|
| [TheRock#2826](https://github.com/ROCm/TheRock/pull/2826) | [ci] Adding sharding for rocprim | @geomin12 | Jan 8 |
| [TheRock#2825](https://github.com/ROCm/TheRock/pull/2825) | [ci] Removing flaky tests | @geomin12 | Jan 8 |
| [TheRock#2803](https://github.com/ROCm/TheRock/pull/2803) | Unified test framework | @lajagapp | Jan 7 |
| [TheRock#2785](https://github.com/ROCm/TheRock/pull/2785) | Adding fixes for ASAN pass | @geomin12 | Jan 6 |

### @HereThereBeDragons (4 pending)

| PR | Title | Author | Waiting Since |
|----|-------|--------|---------------|
| [TheRock#2785](https://github.com/ROCm/TheRock/pull/2785) | Adding fixes for ASAN pass | @geomin12 | Jan 6 |
| [TheRock#2783](https://github.com/ROCm/TheRock/pull/2783) | Add Python 3.14 support (draft) | @subodh-dubey-amd | Jan 6 |
| [TheRock#2782](https://github.com/ROCm/TheRock/pull/2782) | Add Python 3.10 Support | @subodh-dubey-amd | Jan 6 |
| [TheRock#2779](https://github.com/ROCm/TheRock/pull/2779) | Fix Python 3.10 Compatibility | @subodh-dubey-amd | Jan 6 |

### @marbre (3 pending)

| PR | Title | Author | Waiting Since |
|----|-------|--------|---------------|
| [TheRock#2762](https://github.com/ROCm/TheRock/pull/2762) | Adding monitoring badge | @ammallya | Jan 5 |
| [TheRock#2761](https://github.com/ROCm/TheRock/pull/2761) | Enable CI for release branches | @HereThereBeDragons | Jan 5 |
| [TheRock#2783](https://github.com/ROCm/TheRock/pull/2783) | Add Python 3.14 support (draft) | @subodh-dubey-amd | Jan 6 |

### RCCL Reviewers with Mass Assignment

[rccl#2132](https://github.com/ROCm/rccl/pull/2132) has 24 reviewers assigned - this is likely a mass assignment for visibility. Key reviewers to watch:
- @corey-derochie-amd
- @wenkaidu
- @gilbertlee-amd
- @nusislam

---

## Authors Waiting for Review

### @subodh-dubey-amd (3 PRs blocked)

| PR | Status | Blocking Reviewers |
|----|--------|-------------------|
| [TheRock#2783](https://github.com/ROCm/TheRock/pull/2783) | Draft, comments | @HereThereBeDragons, @marbre |
| [TheRock#2782](https://github.com/ROCm/TheRock/pull/2782) | Approved with questions | @HereThereBeDragons, @marbre |
| [TheRock#2779](https://github.com/ROCm/TheRock/pull/2779) | Changes requested | @HereThereBeDragons, @ScottTodd, @geomin12 |

### @lajagapp (2 PRs waiting)

| PR | Status | Blocking Reviewers |
|----|--------|-------------------|
| [TheRock#2803](https://github.com/ROCm/TheRock/pull/2803) | Comments only | @amd-aakash, @gkathirv, @kiranzangam, @jayhawk-commits |
| [TheRock#2721](https://github.com/ROCm/TheRock/pull/2721) | Comments only | Same as above |

### @geomin12 (3 PRs waiting - same day)

| PR | Status | Blocking Reviewers |
|----|--------|-------------------|
| [TheRock#2826](https://github.com/ROCm/TheRock/pull/2826) | New | @jayhawk-commits, @kiran-thumma, @amd-justchen |
| [TheRock#2825](https://github.com/ROCm/TheRock/pull/2825) | New | @jayhawk-commits, @kiran-thumma, @amd-justchen |
| [TheRock#2785](https://github.com/ROCm/TheRock/pull/2785) | Comments | @HereThereBeDragons, @jayhawk-commits |

---

## Ready to Merge (Approved + CI Passing)

| PR | Title | Author | Approvers |
|----|-------|--------|-----------|
| [TheRock#2821](https://github.com/ROCm/TheRock/pull/2821) | ROADMAP.md update | @mgehre-amd | @HereThereBeDragons, @geomin12 |
| [TheRock#2812](https://github.com/ROCm/TheRock/pull/2812) | Bump rocm-systems | @ammallya | @geomin12 |
| [TheRock#2800](https://github.com/ROCm/TheRock/pull/2800) | Fix libstdc++ SLES error | @nunnikri | @raramakr |
| [TheRock#2797](https://github.com/ROCm/TheRock/pull/2797) | Integrate debug-tools | @lumachad | @stellaraccident |
| [TheRock#2761](https://github.com/ROCm/TheRock/pull/2761) | Enable CI for release branches | @HereThereBeDragons | @ScottTodd |
| [rccl#2131](https://github.com/ROCm/rccl/pull/2131) | Cherry-pick UT fix | @Kapil-Shyam-Pawar | @corey-derochie-amd, @rahulvaidya20 |
| [rccl#2122](https://github.com/ROCm/rccl/pull/2122) | Add P2pPolicy check | @karthikarum | @alexander-sannikov, @mustafabar |
| [rccl#2112](https://github.com/ROCm/rccl/pull/2112) | Remove iommu warning | @wenkaidu | @mustafabar |

**Note:** Some of these may be blocked by CI - see CI Health report for details.

---

## rocm-libraries Team Reviews

Many rocm-libraries PRs are assigned to team reviewers (e.g., `@ROCm/hipblaslt-reviewers`). Key individual reviewers needed:

| PR | Team Assigned | Needs Individual Action |
|----|---------------|------------------------|
| [rocm-libraries#3716](https://github.com/ROCm/rocm-libraries/pull/3716) | hipblaslt-reviewers | @talumbau |
| [rocm-libraries#3712](https://github.com/ROCm/rocm-libraries/pull/3712) | sparses-reviewers | In progress |
| [rocm-libraries#3709](https://github.com/ROCm/rocm-libraries/pull/3709) | hipblaslt-reviewers | Waiting |
| [rocm-libraries#3708](https://github.com/ROCm/rocm-libraries/pull/3708) | miopen-reviewers | Approved (@EwanC, @saikubairkota) |

---

## Recommendations

1. **@amd-shiraz is a bottleneck** - 7 PRs pending, including 2 waiting 15+ days. Consider:
   - Redistributing some reviews
   - Setting aside dedicated review time
   - Assigning backup reviewers for older PRs

2. **December PRs still open** - TheRock#2706, #2705, rccl#2115 have been waiting 15-19 days. These need explicit attention or closure.

3. **Ready to merge backlog** - 8+ PRs are approved but not merged. Someone should do a merge sweep.

4. **NO_REVIEWER PRs** - 5 PRs have no reviewers assigned. Per CLAUDE.md guidelines, assign @amd-shiraz as reviewer of last resort if no one else is appropriate.

---
Generated: 2026-01-08T20:00:00Z
