# Review Dynamics Analysis - 2026-01-08

Analysis of interpersonal and process issues in active PRs.

---

## 1. Frustration Indicators

### [TheRock#2779](https://github.com/ROCm/TheRock/pull/2779) - Python 3.10 Compatibility
**Author:** @subodh-dubey-amd | **Status:** Multiple rounds of changes requested

**Signs of frustration:**
- **18 comment responses** from author in quick succession (defensive explaining)
- Reviewer @geomin12 opened with exclamation: *"This issue doesn't fix #2567 as it is unrelated! please unlink that issue in the PR description! it accidentially closed #2567"*
- @HereThereBeDragons: *"still a bit of changes needed here to get it in a good state. also i think there are still unrelated code changes in it"*
- Implicit criticism of AI-generated content: *"please have less verbose description... you have to double-check and trim down the AI generated output"*

**Root cause:** PR scope creep + accidental issue closure + AI-assisted commits creating noise

**Recommendation:** Author may benefit from a quick sync call with @HereThereBeDragons to align on scope before more iterations.

---

### [TheRock#2703](https://github.com/ROCm/TheRock/pull/2703), [#2702](https://github.com/ROCm/TheRock/pull/2702), [#2698](https://github.com/ROCm/TheRock/pull/2698) - Test PRs
**Author:** @NolanHannaAMD | **Status:** All got "CHANGES_REQUESTED" to close

**Pattern:** Author opened multiple "test" PRs for CI experiments. Reviewer @geomin12 responded to all three with identical message:
> *"let's close this PR and run tests with workflow_dispatch :)"*

**Assessment:** Friendly but repetitive. Author may not have known about workflow_dispatch. No frustration, but indicates **process gap** - contributors need documentation on how to test CI changes without opening PRs.

---

## 2. Uncertainty / Not Sure How to Proceed

### [TheRock#2772](https://github.com/ROCm/TheRock/pull/2772) - Memory Monitoring RFC
**Author:** @dezhiAmd | **Status:** Discussion phase

**Signs of uncertainty:**
- RFC format but disagreement on approach
- @ScottTodd pushes back on the entire design direction: *"Using existing monitoring tools seems like a better solution along multiple axes. We shouldn't be so dismissive of it. Custom monitoring code carries a very high cost"*
- Author defending scope: explaining that CI workflows "need changes so that workflow inputs like monitor_memory can be passed"
- Discussion about whether 50MB RAM overhead is "negligible"

**Sticking point:** Fundamental disagreement on build vs. buy decision for monitoring

**Recommendation:** This needs an **offline architecture discussion** before more RFC iterations. Schedule a 30-min call between @dezhiAmd, @ScottTodd, and @geomin12 to align on approach.

---

### [rccl#2099](https://github.com/ROCm/rccl/pull/2099) - GDA/rocshmem Alltoall
**Author:** @nusislam | **Status:** 24+ comments, approved but complex

**Signs of uncertainty:**
- Multiple reviewers asking same questions (duplication of effort)
- @atulkulk: *"Is `all_pipeline` just a placeholder for now? I do not see it being used"*
- @alex-breslow-amd: *"I had the same question"*
- Debate on error handling philosophy:
  - @atulkulk: *"We should be returning `ncclSystemError`... RCCL should not abort"*
  - @nusislam: *"Rocshmem is not enabled by default. Let's keep abort for now"*

**Assessment:** Technical uncertainty about error handling conventions. The author is making judgment calls that reviewers question but don't block.

**Recommendation:** Document RCCL error handling guidelines so future PRs have clear precedent.

---

## 3. Arguments Needing Offline Resolution

### [TheRock#2772](https://github.com/ROCm/TheRock/pull/2772) - Memory Monitoring RFC ⚠️ NEEDS ATTENTION

**The disagreement:**
| Position | Advocate |
|----------|----------|
| Custom Python monitoring scripts | @dezhiAmd (author) |
| Use existing cloud monitoring tools | @ScottTodd |

**Key friction point:**
> @ScottTodd: *"Custom monitoring code carries a very high cost (just look at the complexity of this RFC)... Our build machines where we most need monitoring are all cloud VMs with automated system monitoring"*

> @ScottTodd: *"As mentioned multiple times during code reviews, these workflows are not an exhaustive list and we need a solution that scales"*

The phrase "as mentioned multiple times" suggests this debate has been ongoing and isn't resolving through async comments.

**Action needed:** TL should facilitate an offline discussion to reach consensus on monitoring strategy.

---

### [rccl#2085](https://github.com/ROCm/rccl/pull/2085) - Virtual Device Enablement
**Author:** @PJAvinash | **Status:** Changes requested, extended discussion

**The disagreement:**
- @corey-derochie-amd requesting significant code be removed: *"We don't want to refactor this code as this poses a risk to NCCL sync merges, so all these changes should be undone"*
- Author pushing back on logging level: *"When user is choosing NCCL_IB_MERGE_NICS = 0 and NCCL_NET_FORCE_MERGE=... RCCL is failing due to conflicting inputs from user. It was difficult to trace the root cause without this warning"*
- Reviewer requesting wholesale removal: *"I've reviewed this added code... these changes should be undone"*

**Core tension:** Author wants to add defensive code/logging; reviewer wants minimal diff for NCCL merge compatibility.

**Recommendation:** This is a policy decision about NCCL compatibility vs. usability improvements. Needs TL guidance.

---

## 4. Nit-Picky Back and Forth

### [TheRock#2761](https://github.com/ROCm/TheRock/pull/2761) - Release Branch CI
**Author:** @HereThereBeDragons | **Reviewers:** @ScottTodd, @marbre

**Pattern:** Many small suggestions but constructive:
- Whitespace nits
- Environment variable naming (`GITHUB_REF` vs `GITHUB_REF_NAME`)
- Comment wording refinements
- 17+ inline comments, but tone is collaborative

**Assessment:** This is **healthy code review** - detailed but professional. Author responding well:
> @HereThereBeDragons: *"i will add something like that now. but i would argue that the branch is one of the things that should always be set and otherwise fail?"*

**No action needed** - this is working as intended.

---

### [TheRock#2779](https://github.com/ROCm/TheRock/pull/2779) - Python 3.10 (again)
**Pattern that's problematic:**
- Many comments on the same theme (unrelated changes mixed in)
- @HereThereBeDragons asking 6 variations of "why is this relevant for py 3.10 support?"
- Author responding to each individually instead of doing one cleanup pass

**Assessment:** The PR has scope issues causing **repetitive feedback**. Author should have done one comprehensive cleanup commit addressing all "unrelated change" comments at once.

---

### [rccl#2126](https://github.com/ROCm/rccl/pull/2126) - IFC Indirect Functions (Draft)
**Pattern:** Heavy suggestions for code deduplication:
- @alex-breslow-amd: *"I'm concerned about this duplication"*
- *"Consider making more concise"* (with macro suggestion)
- *"I think templating or using macros in this code might reduce the amount of boiler plate"*
- Same comment 5+ times on different code blocks

**Assessment:** Valid feedback but author may be overwhelmed by volume. Since it's a draft, this level of feedback may be premature.

---

## 5. Summary: PRs Needing TL Attention

| PR | Issue | Urgency | Action |
|----|-------|---------|--------|
| [TheRock#2772](https://github.com/ROCm/TheRock/pull/2772) | Architecture disagreement on monitoring | HIGH | Schedule offline discussion |
| [rccl#2085](https://github.com/ROCm/rccl/pull/2085) | NCCL compatibility vs. usability tension | MEDIUM | Provide policy guidance |
| [TheRock#2779](https://github.com/ROCm/TheRock/pull/2779) | Scope creep, many iterations | MEDIUM | Author needs sync with reviewer |
| [TheRock#2703](https://github.com/ROCm/TheRock/pull/2703) etc. | Process gap - testing CI changes | LOW | Document workflow_dispatch process |

---

## 6. Positive Patterns Observed

- **[TheRock#2761](https://github.com/ROCm/TheRock/pull/2761)**: High-quality review dialogue between @HereThereBeDragons and @ScottTodd
- **[rccl#2099](https://github.com/ROCm/rccl/pull/2099)**: Despite complexity, reviewers engaging constructively
- **[TheRock#2721](https://github.com/ROCm/TheRock/pull/2721)**: @lajagapp responding professionally to feedback, making requested changes
- **[rocm-libraries#3718](https://github.com/ROCm/rocm-libraries/pull/3718)**: Quick approval with constructive context sharing

---
Generated: 2026-01-08T20:15:00Z
