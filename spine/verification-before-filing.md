# Verification Before Filing

> This is the production skill I run, published with two adjustments noted in the
> repository disclaimer: the tools it calls are disclosed (see the Iron Law), and the one
> illustrative reference name has been genericized. Nothing else is changed. It is the one
> spine component shipped fully worked; everything else in `spine/` is a template.

## Overview
Claiming work product is ready without verification is dishonesty, not efficiency — and in
this domain it is also a certification problem: everything filed carries the attorney's
37 C.F.R. § 11.18 certification, and this gate is how a draft earns the right to be signed.

**Core principle:** Evidence before claims, always.
**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law
```
NO "READY" CLAIMS WITHOUT FRESH TOOL EVIDENCE IN THIS SESSION
```
If the tool call that proves a fact was not run in this session, the fact is unverified.

Verification runs through a **live-authority backbone** that pulls current primary sources
on demand. Mine is **PocketPart** — disclosure: PocketPart is my own product — which
supplies the calls this skill uses (`uspto_*`, `epo_*`, `ccd_*`, `caselaw_*`,
`mpep_*` / `cfr_*` / `usc_*`, `bluebook_*`, `pta_calculate`, and fee lookups via
`PocketPart:web_search`), plus the docket system for dates. **Substitute any equivalent
source of live primary authority; the discipline is what matters, not the vendor.** Confirm
the connection with `PocketPart:_status` if not already done this session. If the backbone
is unavailable, run the gate manually against Patent Center / MPEP online / eCFR and say
so — it is never skipped.

## The Gate Function
```
BEFORE claiming any deliverable is ready, accurate, or complete:
1. IDENTIFY: What tool call proves each factual claim in it?
2. RUN: Execute each call (fresh, complete)
3. READ: The full output — the passage, the date, the fee, the status
4. VERIFY: Does the output confirm the claim as written?
   - If NO: Fix the deliverable, state actual status with evidence
   - If YES: State the claim WITH the evidence
5. ONLY THEN: Mark ready for attorney review
Skip any step = an unverified filing wearing a verified filing's clothes
```

## Common Failures
| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| "The cited reference does not teach element X" | `uspto_odp_get_full_text` pull; passage read at the pinpoint | Training memory; "I read it earlier"; the examiner's characterization |
| "Cite supports the argument" | `caselaw_get_opinion` on the cluster; holding confirmed; `caselaw_get_citations_network` cited_by for negative treatment | The case name "sounding right" |
| "Bluebook-correct" | `caselaw_format_citation` / `bluebook_validate` output: Valid | Eyeballing it |
| "Deadline is [date]" | Docket entry + OA cover date re-checked this session | Arithmetic in the letter |
| "Amendment matches entered claims" | Wrapper CLM pull; status identifiers diffed | The last draft in this conversation |
| "Fee is $X" | Current-schedule lookup with retrieval date | Any prior estimate; memory |
| "IDS is complete" | `ccd_get_citations` diff re-run; foreign inbox swept | "We cited everything last time" |
| "Subagent finished Task 4" | The deliverable pulled and checked | The subagent's success report |
| "Spec supports the amendment" | The paragraph pulled and quoted | "It's in there somewhere" |

## Red Flags — STOP
- "Should," "probably," "I believe the reference says"
- Expressing satisfaction ("Done!", "Ready to file!") before running the gate
- About to hand a draft to the attorney without the evidence list attached
- Trusting a subagent's or associate's report without pulling the artifact
- Tired, deadline-pressured, and wanting the matter over — that is when files get burned
- **ANY wording implying accuracy without a tool call behind it**

## Rationalization Prevention
| Excuse | Reality |
|--------|---------|
| "The associate already checked" | Verify independently. Their check is not in this record. |
| "I pulled it last week" | Wrappers change. Pull it fresh. |
| "It is just an internal memo" | Internal memos become the basis for filings. |
| "It is just a reporting letter" | Clients quote letters back in disputes. |
| "The examiner quoted it, so it is accurate" | Examiners misquote. That is often the whole case. |
| "Quota/rate limits make re-pulling wasteful" | Batch the pull correctly the first time; never skip it. |
| "Just this once" | No exceptions. |

## Output Format
The gate produces an **evidence appendix** attached to the deliverable: each factual claim,
the tool call that proved it, and the confirming output (one line each). A deliverable
without its evidence appendix is not ready for attorney review.

## The Bottom Line
Run the tool. Read the output. THEN claim the result. The attorney's signature — and the
client's patent — sit on top of this gate. Non-negotiable.

## Accuracy Is Not Quality
This gate proves **accuracy** (is every fact true?), not **quality** (is the work good?). A
complete evidence appendix does not mean the deliverable is well-drafted, well-argued, or
strategically sound — that judgment is the quality rubric (`spine/quality-rubric.template.md`),
applied through the three-reader review (`spine/three-reader-review.md`). A Remarks section
can be 100% verified and still be a strategic donation. **Run both gates.** Green evidence
appendix + zero open Critical/Important on the rubric = ready for the attorney.
