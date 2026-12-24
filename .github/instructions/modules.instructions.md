---
applyTo: "modules/**"
---

# Lab and facilitator guides

Each module folder has a learner guide (`README.md`) and facilitator notes (`facilitator.md`). Start a new module from `modules/_template/`. The templates are for authors only and aren't published to the Pages site.

## Learner guide (`README.md`)
1. Title, one-line outcome, duration, audience, then a `## What you'll learn` table with one row per lab, linked to the lab's heading.
2. Before you start: required role or settings, and the GitHub Skills exercise to finish first (if any).
3. Labs: `## Lab N: <title>`, each with *Why it matters* (2–3 sentences), numbered steps (one action per step) and *You should see…*. Keep the heading visible, and wrap everything under it in `<details markdown="block">` with `<summary><strong>Show lab</strong></summary>`, so each lab is collapsible.
4. Next step: the module that follows.
5. References: GitHub Docs links only. CodeQL's own docs at codeql.github.com are allowed for QL language references.
6. Footer: `Last verified: YYYY-MM-DD`.

Learner guides must not link to `facilitator.md` or `docs/facilitator-guide.md`. Those files are excluded from the Pages site.

## Facilitator notes (`facilitator.md`)
Timing table, talk-track bullets, answer key (expected alerts and results), common snags, demo-mode shortcuts. If you change a lab, update the answer key when the expected results change. Keep each `##` heading visible, and wrap the section under it in `<details markdown="block">` with `<summary><strong>Show section</strong></summary>`.

## Copyable text
Put every command, search query or field value that the reader runs, types or pastes in its own fenced code block (`bash` for commands, `text` for everything else), so the site shows a copy button. Keep file paths, names and values that are only mentioned inline. Table cells stay inline.

## Tone
Learners are new to these GitHub Advanced Security concepts, so guides use plain prose and official GitHub terminology only. Don't add Burrow jokes, story lines or themed metaphors (such as "tunnels" or "locks") to learner guides or facilitator notes. Burrow's names and seed data can appear where a step needs them, but describe them in GitHub terms.

## Verification status
- A human maintainer dry-runs each module in a sandbox org. Only stamp `Last verified` after a successful dry run, never as part of an agent edit.
- A module without a stamped date is unverified. It shows:
  - a `> [!WARNING]` 🚧 banner directly under the title of its `README.md`,
  - 🚧 after its title in `_config.yml` (for M5, also in the `parent` of `app-csharp/README.md`),
  - 🚧 in its link text and a `🚧 Not yet tested` status in the root `README.md` module table.
- When a dry run succeeds, remove those markers and leave the root `README.md` status cell blank. Keep the verification date only in the learner guide footer.
- GitHub UI labels and CodeQL results change over time. When you touch a step, recheck it against current GitHub Docs.
