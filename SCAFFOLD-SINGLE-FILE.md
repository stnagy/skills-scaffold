# IP Skill Suite — Scaffold (single-file bundle)

Every file in the `skills-scaffold` repository, concatenated into one document so you
can hand the whole scaffold to an AI assistant in a single paste or upload. No zip, no
repository browsing, no plugins required.

**Provenance.** Generated from `github.com/stnagy/skills-scaffold` at commit
`e7d7ca349286` (2026-07-26). The repository is canonical; this file is a dated snapshot.
If the two disagree, the repository wins. Re-download before relying on anything here.

**This is not legal advice and does not create an attorney-client relationship.** See
the DISCLAIMER section below. Every legal authority referenced by any skill must be
verified against a primary source, live, before you rely on it.

## How to use this

1. Paste or upload this file into Claude, ChatGPT, or another assistant, together with
   the essay it accompanies.
2. Describe your role, your practice area, and the tasks you actually repeat.
3. Ask the assistant to **interview you** before it writes anything. That one
   instruction produces markedly better skills than asking it to generate a suite cold.
4. Ask it to draft your router first, then one domain skill, then wire both to the
   verification gate.

If you would rather start small, skip to `spine/verification-before-filing.md` below and
build only that. It is the highest-return single piece.

## What is in here

A note on cross-references: files in the repository link to each other by relative path
(for example `../../spine/quality-rubric.template.md`). Those paths are preserved
verbatim below. In this bundle they refer to the correspondingly named sections.


### Start here

  1. `README.md`
  2. `DISCLAIMER.md`
  3. `docs/architecture.md`

### The router

  4. `router/router.md`

### The shared verification spine

  5. `spine/verification-before-filing.md`
  6. `spine/quality-rubric.template.md`
  7. `spine/three-reader-review.md`
  8. `spine/definition-of-done.template.md`
  9. `spine/volatile-authorities.template.md`

### Process and domain skills

 10. `skills/README.md`
 11. `skills/process/_template.process-skill.md`
 12. `skills/process/example.brainstorm-a-matter.md`
 13. `skills/domain/_template.domain-skill.md`

### Repository meta (trim these if you are short on context)

 14. `CONTRIBUTING.md`
 15. `LICENSE`

15 files total.



==============================================================================
==  SECTION: Start here
==============================================================================



==============================================================================
==  FILE: README.md
==============================================================================

# IP Skill Suite — Starter

A reference implementation of the architecture described in the essay **"Build Your Own IP Skill Suite."** It is a scaffold, not a product. It shows the *shape* of a disciplined skill suite for legal work and gives you working templates to build your own.

This repository is deliberately incomplete. It ships the architecture, the router pattern, the skill templates, and one fully worked skill — the verification gate. It does **not** ship a domain-skill library, a populated quality rubric, exemplar work product, or any dated legal authorities. Those omissions are the point, and the sections below explain why.

> **This is not legal advice, and it does not create an attorney-client relationship. See [DISCLAIMER.md](DISCLAIMER.md) before using any of it.** Every legal authority referenced by a skill must be verified against a primary source, live, before you rely on it.

## The four-part architecture

A working suite has four parts:

1. **A router** — an entry rule that reads the task and loads the right skill, with its standards, before the model does anything else. See [`router/router.md`](router/router.md).
2. **Process skills** — these set posture and approach (how to brainstorm a matter, how to diagnose a stalled prosecution, how to turn a strategy into a plan). See [`skills/process/`](skills/process/).
3. **Domain skills** — these execute a specific work product (draft a claim set, respond to a rejection, clear a disclosure obligation). See [`skills/domain/`](skills/domain/).
4. **A shared verification spine** — cross-cutting standards applied before the agent returns an answer: an accuracy gate, a quality gate, a definition of done, and a volatile-authorities list. See [`spine/`](spine/).

Full explanation in [`docs/architecture.md`](docs/architecture.md).

## What ships, and what does not

| Layer | In this repo | Why |
|---|---|---|
| Scaffolding (router, templates, architecture) | **Yes** | This is the method. It is meant to be copied. |
| One worked process skill | **Yes, illustrative** | Shows the shape. Generic, not derived from any real matter. |
| The verification gate (accuracy gate) — `spine/verification-before-filing.md` | **Yes, fully worked** | The one skill every practitioner should build first. |
| Domain-skill library | **No** | Held back. The execution logic is the accumulated know-how. |
| Quality rubric, populated | **No — template only** | Your rubric is anchored by *your* exemplars, which cannot be copied off a shelf. See below. |
| Exemplar work product | **No, ever** | Confidential and non-transferable by nature. |
| Volatile authorities (values) | **No — structure only** | Dated facts rot. A stale public value is a liability. Verify live. |

## Why the quality layer ships empty

The accuracy gate ports to anyone. A good exemplar does not, because a good exemplar has to be *your* work product, in *your* voice, for *your* practice. So the quality rubric here is a template you populate with your own gold-standard examples. That is not stinginess. It is the honest truth that the quality layer is the one part of a suite you cannot inherit from someone else.

## Quick start

1. Read [`docs/architecture.md`](docs/architecture.md).
2. Read the one worked skill, [`spine/verification-before-filing.md`](spine/verification-before-filing.md), end to end.
3. Copy [`skills/domain/_template.domain-skill.md`](skills/domain/_template.domain-skill.md) and build your first domain skill.
4. Wire the router ([`router/router.md`](router/router.md)) to load it.
5. Populate [`spine/quality-rubric.template.md`](spine/quality-rubric.template.md) and [`spine/volatile-authorities.template.md`](spine/volatile-authorities.template.md) with your own material.

## Scope and contributions

This is a read-only reference implementation. See [CONTRIBUTING.md](CONTRIBUTING.md). Fork it freely; adapt it to your practice; keep your own version private if you prefer.

## License

[MIT](LICENSE). No warranty. Read [DISCLAIMER.md](DISCLAIMER.md).



==============================================================================
==  FILE: DISCLAIMER.md
==============================================================================

# Disclaimer

**Not legal advice.** This repository is an educational reference implementation. Nothing in it is legal advice, and using it does not create an attorney-client relationship with the author or anyone else.

**You remain responsible.** If you are a practitioner, the work product an AI system produces under your direction is yours. You are responsible for it under your own jurisdiction's rules of professional conduct and, before the USPTO, under 37 C.F.R. § 11.18, which certifies — after an inquiry reasonable under the circumstances — that the factual and legal contentions in every paper you present have support. No skill in this repository discharges that duty. The skills are designed to *assist* the inquiry, not to replace your judgment or your signature.

**Verify every authority, live.** Fees change. Programs sunset. Case law moves. Any statute, rule, case, fee, or program referenced anywhere in this repository or produced by a skill built from it must be confirmed against a current primary source before you rely on it. The `spine/volatile-authorities.template.md` file ships empty for exactly this reason.

**No guarantee of accuracy.** A verification step reduces the risk of hallucinated or stale authority. It does not eliminate it. A model can misread a source it retrieved, and a self-reported check can be wrong. Treat every output as a draft to be reviewed, never as a finished, verified product.

**Attorney advertising.** Depending on your jurisdiction, publishing or adapting this material under your professional identity may constitute attorney advertising. Confirm the applicable rules before you attach your firm to it.

**Confidentiality.** Do not place client-confidential information into a cloud AI system that is not configured to protect it. Do not commit client work product, client-derived heuristics, or identifiable matter details to any public repository, including a fork of this one.



==============================================================================
==  FILE: docs/architecture.md
==============================================================================

# The architecture

A working skill suite has four parts. This document is the short version; the full argument is in the essay "Build Your Own IP Skill Suite."

## 1. The router

You approach different problems using different strategies, and so should AI. The router is an entry rule that reads the task and loads the right skill, with its standards, before the model does anything else. Without it, an AI treats a task like "analyze this Office Action and the cited references" as an open-ended writing prompt, when it is in fact a known and repeatable task with common strategies, traps, and a preferred work product.

See [`../router/router.md`](../router/router.md).

## 2. Process skills

These set posture and approach. How to brainstorm a matter. How to diagnose why a prosecution has stalled. How to turn a strategy into a plan. Process decides how to think about the problem.

See [`../skills/process/`](../skills/process/).

## 3. Domain skills

These execute a specific work product. Draft a claim set. Respond to a rejection. Clear a disclosure obligation. Domain executes once thinking has concluded.

You will build many more domain skills than process skills, but the process skills are what keep the domain skills from starting from the wrong place. This repository ships the domain *template* only; the library itself is where a practice's accumulated know-how lives, and it is not published here.

See [`../skills/domain/`](../skills/domain/).

## 4. The shared verification spine

Cross-cutting standards applied before the agent returns an answer. Four parts:

1. **Accuracy gate** — verification, with a required appendix. No assertion without fresh evidence. This is the one skill worth building first, and it is the only spine component shipped fully worked here: [`../spine/verification-before-filing.md`](../spine/verification-before-filing.md).
2. **Quality gate** — a rubric that defines what good work looks like, applied by a siloed three-reader review. See [`../spine/quality-rubric.template.md`](../spine/quality-rubric.template.md) and [`../spine/three-reader-review.md`](../spine/three-reader-review.md).
3. **Definition of done** — a checklist the agent must complete or explain. See [`../spine/definition-of-done.template.md`](../spine/definition-of-done.template.md).
4. **Volatile-authorities list** — every dated or moving fact in one place, marked verify-live. See [`../spine/volatile-authorities.template.md`](../spine/volatile-authorities.template.md).

The spine does not make the model a lawyer. It makes the model's output safe for a lawyer to sign. The model drafts. The attorney signs.



==============================================================================
==  SECTION: The router
==============================================================================



==============================================================================
==  FILE: router/router.md
==============================================================================

# Router — entry rule

The router is the first thing that runs. Its job is to refuse to let the model free-style a task it should be recognizing.

## Rule

Before producing any substantive output:

1. **Read the task** and classify it against the skill index below.
2. **If a skill matches,** load that skill and its standards, and follow it. Do not begin work until the matching skill is loaded.
3. **If no skill matches,** say so plainly, propose the closest process skill (to establish posture first), and ask before proceeding.
4. **Always load the spine.** Every domain skill invokes the accuracy gate and the definition of done before returning. No exceptions.

## Skill index (template)

Replace these rows with your own skills. The point is that the router maps a recognizable task to a skill, not to a blank prompt.

| If the task is... | Load this skill | Type |
|---|---|---|
| "Brainstorm / scope a new matter" | `skills/process/example.brainstorm-a-matter.md` | process |
| "Diagnose why this prosecution is stuck" | *(your process skill)* | process |
| "Respond to this Office Action" | *(your domain skill)* | domain |
| "Draft / review this claim set" | *(your domain skill)* | domain |
| "Is this ready / accurate / final?" | `spine/verification-before-filing.md` | spine |

## Note

The router is intentionally simple. Its value is not cleverness; it is the discipline of always selecting a known genre and its standards before drafting.



==============================================================================
==  SECTION: The shared verification spine
==============================================================================



==============================================================================
==  FILE: spine/verification-before-filing.md
==============================================================================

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



==============================================================================
==  FILE: spine/quality-rubric.template.md
==============================================================================

# Quality rubric — template

> **This ships empty on purpose.** The accuracy gate ports to anyone. A quality rubric does not, because it is anchored by *your* exemplars — your gold-standard work product, in your voice, for your practice. Populate this with your own examples. It is the one part of a suite you cannot inherit from someone else.

The quality gate answers a different question than the accuracy gate. Accuracy asks: *is every fact true?* Quality asks: *is the work good?* A document can pass one and fail the other in either direction. Keep them separate.

## How to fill this in

For each kind of work product you produce, write the criteria that separate good work from adequate work in that genre. Anchor each criterion to one of your own sanitized exemplars (kept private — do not commit exemplars to a public repository).

## Criteria (replace with your own)

- **Responsiveness** — [does the work product actually answer what was asked / address what the other side said?]
- **Correct standard** — [does it apply the right legal standard, not a plausible-sounding wrong one?]
- **Completeness** — [are all required elements present? Anchor to your definition of done.]
- **No collateral damage** — [does it avoid creating a future problem — an unnecessary concession, an estoppel, an admission?]
- **Clarity and voice** — [does it read the way your practice's work reads?]
- **[your criterion]** — [...]

## Application

The rubric is the standard. The method for applying it is the three-reader review — see [`three-reader-review.md`](three-reader-review.md). The rubric defines *what* good looks like; the three readers are *who* holds it to that standard.



==============================================================================
==  FILE: spine/three-reader-review.md
==============================================================================

# Three-reader review — the method

The quality rubric is the standard. This is the method that applies it. It is an adversarial review by three readers, each run as an isolated reviewer so they do not share a blind spot.

## The readers (template — set your own)

The three readers below are a common set for patent work. Replace or adjust them for your practice. What matters is that each reader has a distinct, adversarial vantage point.

1. **The examiner** — reads for a reason to maintain the rejection or reject the filing.
2. **Opposing counsel in ten years** — reads the file for a way to invalidate or work around what you filed.
3. **The client's general counsel** — reads for whether this was sound, complete, and worth the fee.

## The rule of isolation

- Each reader runs **siloed from the others**, so their criticisms do not cross-contaminate.
- Each reader runs **siloed from the agent that drafted the work**, so no reviewer inherits the drafter's assumptions or defends its choices.
- Each reader is handed **only the finished work product** and the quality rubric, and reports its findings back to the orchestrator.

A reviewer who helped build the draft will defend it. A fresh adversary handed only the finished paper will attack it. The attack is the point: you want the versions of these readers you control to find the problems before the real ones do.

## Output

Each reader returns a short list of specific weaknesses, tied to rubric criteria. The orchestrator collects them, de-duplicates, and returns them for revision. Findings are advisory to the human; they do not auto-edit the work product.



==============================================================================
==  FILE: spine/definition-of-done.template.md
==============================================================================

# Definition of done — template

The definition of done is the checklist a domain skill must complete before anything is called final. If the model cannot complete an item, it does not quietly drop it. It says so, and it gives the reason why.

Replace the generic items below with the acceptance criteria for your specific work product. A definition of done is observable — each item is something you can check, not a vibe.

## Checklist (replace with your own)

- [ ] The task matches the loaded skill, and the skill's procedure was followed in order.
- [ ] Every factual assertion passed the **accuracy gate**, and the verification appendix is attached.
- [ ] No assertion remains unverified. (If any does, it is flagged and returned, and the work product is **not** final.)
- [ ] The work product meets every criterion in the **quality rubric**.
- [ ] The **three-reader review** ran, and each reader's findings were addressed or explicitly noted.
- [ ] All dated authorities were checked against a live source. (See `volatile-authorities.template.md`.)
- [ ] The output has the required structure and format for this work product.
- [ ] [your acceptance criterion]

## Rule

If any box cannot be checked, the model must state which one, and why, rather than presenting the work as done.



==============================================================================
==  FILE: spine/volatile-authorities.template.md
==============================================================================

# Volatile authorities — template

> ⚠️ **VERIFY LIVE BEFORE RELYING.** This file ships **empty of values on purpose.** Fees change. Programs sunset. Case law moves. A dated value committed to a public repository is a liability, because it looks authoritative long after it is wrong. Do not populate this file with static values and treat them as current. Every entry is an anchor that points you to the live source — never the operative source itself.

## What this file is for

Every dated or moving fact the suite depends on lives here, in one place, rather than scattered across a dozen skills where each is a separate thing to forget. When the law moves, the fix is one edit here, not a hunt. This is what keeps a suite from rotting into confident, well-formatted, out-of-date advice.

## Format

Fill in your own entries. Keep the "as of" date and the live-verification pointer on every row. The status column is a note to yourself, not something to rely on.

| Authority | Type | Note (as of DATE) | Where to verify live |
|---|---|---|---|
| *[e.g., a named fee]* | fee | *illustrative only — verify* | *[primary source / official schedule]* |
| *[e.g., a named pilot program]* | program | *illustrative only — verify* | *[agency page / Federal Register]* |
| *[e.g., an unsettled line of cases]* | case law | *illustrative only — verify* | *[court / reporter / docket]* |

## Rule for every skill that touches a dated fact

A skill may not assert a fee, a deadline, a program status, or the state of a moving line of case law from memory. It must pull the current value from the live source named here and run it through the accuracy gate. If it cannot, it flags the item as unverified.



==============================================================================
==  SECTION: Process and domain skills
==============================================================================



==============================================================================
==  FILE: skills/README.md
==============================================================================

# Skills

Two flavors.

**Process skills** set posture and approach — how to *think* about a problem before executing. They are few, and they keep the domain skills from starting from the wrong place. See [`process/`](process/).

**Domain skills** execute a specific work product — the actual thing you file, send, or produce. They are many. Every domain skill must invoke the shared spine (the accuracy gate and the definition of done) before it returns. See [`domain/`](domain/).

Both flavors are built to reveal the same four things a bare prompt will not:

1. **The job** — what the task actually is, its goal and scope.
2. **The expected output** — what a correct, complete deliverable looks like, down to its structure.
3. **The failure cases** — the specific ways this kind of work goes wrong, named in advance.
4. **The evidence used to judge quality** — the sources the work must rest on, and the standard it is held to.

Use the templates in each folder as your starting point.



==============================================================================
==  FILE: skills/process/_template.process-skill.md
==============================================================================

# [Process skill name] — template

A process skill sets posture. It decides how to think about a problem before any drafting begins. Fill in each section.

## The job
What is this skill for? State the goal and the scope in one or two sentences. A process skill's job is usually to *frame* a problem, not to produce a filing.

## When the router should load this
The recognizable task or trigger that should cause this skill to run (e.g., "a new matter with no defined strategy," "a result that contradicts expectations").

## Posture
How the model should approach the problem: what questions to ask first, what to establish before proposing anything, what order to think in. This is the heart of a process skill.

## Expected output
What this skill hands back — usually a framing, a set of options, or a plan, not a final work product. Describe its structure.

## Failure cases
The specific ways this kind of thinking goes wrong (e.g., jumping to a solution before the goal is clear, anchoring on the first option, ignoring posture or constraints). Name them so the model watches for them.

## Hand-off
Which domain skill or skills typically run after this one, once thinking has concluded.



==============================================================================
==  FILE: skills/process/example.brainstorm-a-matter.md
==============================================================================

# Brainstorm a matter — example process skill

> Illustrative and generic. It is not derived from any real matter and is meant to show the *shape* of a process skill, not to be used as-is.

## The job
Establish the client's goal, posture, and constraints for a new matter before any work product is drafted. Produce a framing and a short set of options, not a filing.

## When the router should load this
Any new matter, decision, or recommendation where the strategy is not already defined. Load this before any domain skill runs.

## Posture
Ask, in this order, before proposing anything:

1. **Goal.** What does the client actually want to achieve, in business terms, not just legal terms?
2. **Posture.** Where does the matter stand right now? What has already happened, and what deadlines or bars are running?
3. **Constraints.** Budget, timeline, risk tolerance, and any confidentiality or disclosure limits.
4. **Options.** Only after the first three are clear, lay out the realistic paths, with the trade-offs of each stated plainly.

Do not recommend a single path until the goal, posture, and constraints are on the table. If any of the three is unknown, say so and ask.

## Expected output
A short framing memo: the goal in one line, the current posture, the binding constraints, and two to four options with their trade-offs. No drafting of the eventual work product.

## Failure cases
- Proposing a solution before the goal is clear.
- Anchoring on the first option and arguing for it rather than laying out alternatives.
- Treating a legal question as settled when the facts that decide it are unknown.
- Ignoring a running deadline or statutory bar.

## Hand-off
Once the strategy is chosen, route to the relevant domain skill to execute it.



==============================================================================
==  FILE: skills/domain/_template.domain-skill.md
==============================================================================

# [Domain skill name] — template

A domain skill executes a specific work product. Fill in each section. Every domain skill must invoke the spine before it returns.

> **Note on scope.** This repository ships the domain *template* only. A real domain-skill library — the Office Action responder, the claim reviewer, the disclosure-obligation skill, and so on — is where a practice's accumulated know-how lives, and it is not published here.

## The job
What specific work product does this skill produce? State it in one sentence.

## When the router should load this
The recognizable task or trigger (e.g., "respond to this Office Action," "review this claim set before filing").

## Inputs required
What the skill needs before it can start, and what it should do if an input is missing.

## Procedure
The step-by-step execution. Be explicit about the order. Where a step depends on a fact, a rule, a fee, or a case, the step must call for *fresh, verified evidence* — never a value recalled from training. Reference `../../spine/volatile-authorities.template.md` for anything dated.

## Expected output
What a correct, complete deliverable looks like, down to its structure and format.

## Failure cases
The specific ways this work product goes wrong. Name them so the model watches for them.

## Spine (required before returning)
- Run the **accuracy gate** (`../../spine/verification-before-filing.md`). No assertion without fresh evidence. Attach the verification appendix.
- Apply the **quality rubric** (`../../spine/quality-rubric.template.md`) via the **three-reader review** (`../../spine/three-reader-review.md`).
- Complete the **definition of done** (`../../spine/definition-of-done.template.md`), or explain each item you could not complete and why.



==============================================================================
==  SECTION: Repository meta (trim these if you are short on context)
==============================================================================



==============================================================================
==  FILE: CONTRIBUTING.md
==============================================================================

# Contributing

This is a read-only reference implementation. It is published to demonstrate an architecture, not to be maintained as a community project.

- **Issues and pull requests** for the legal content are not being accepted. The substance is deliberately opinionated and tied to one practice.
- **Fork freely.** Copy it, adapt it, and build your own suite on top of it. That is the intended use.
- **Keep your fork clean.** Do not commit client-confidential information, client-derived logic, exemplar work product, or dated legal authorities to a public fork. See [DISCLAIMER.md](DISCLAIMER.md).

If you find a plain error in the scaffolding (a broken link, a typo), a small correction is welcome. Anything touching legal substance should live in your own fork, tuned to your own practice and verified against current authority.

## The single-file bundle

[SCAFFOLD-SINGLE-FILE.md](SCAFFOLD-SINGLE-FILE.md) is generated, not written. It concatenates every file in the repository into one document so the whole scaffold can be handed to an assistant in a single paste. CI rebuilds it on every push to `main`.

- **Never hand-edit it.** Your changes will be overwritten on the next push. Edit the source file instead.
- **Adding a file to the repository means adding it to `ORDER`** in [tools/build_bundle.py](tools/build_bundle.py). Ordering is editorial and cannot be inferred from the filesystem, so the generator refuses to run until the two agree. CI fails by design when they do not: a file silently missing from the bundle is the failure worth preventing, and a build that goes red is cheaper than a reader who never learns a piece was left out.
- **Deleting a file means removing it from `ORDER`** as well. The same gate runs in both directions.

[tools/verify_bundle.py](tools/verify_bundle.py) re-parses the finished bundle and byte-compares every embedded file against its source. It shares no logic with the generator, which is the point — a verifier that reuses the generator's code verifies nothing.



==============================================================================
==  FILE: LICENSE
==============================================================================

MIT License

Copyright (c) 2026 Stephen Nagy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.



==============================================================================
==  END OF BUNDLE — 15 files from commit e7d7ca349286 (2026-07-26)
==============================================================================
