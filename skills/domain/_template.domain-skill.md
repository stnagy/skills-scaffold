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
