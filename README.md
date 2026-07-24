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
