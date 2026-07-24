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
