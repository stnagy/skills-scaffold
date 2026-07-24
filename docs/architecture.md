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
