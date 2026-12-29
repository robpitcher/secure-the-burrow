# Copilot instructions for secure-the-burrow

This repo is an instructor-led GitHub Advanced Security workshop, published as a template repo. A learner or squad selects **Use this template** and works in their own copy. The repo is the catalog, the lab guides and the lab code; there's no separate frontend, provisioning system or bundle.

## Principles
- Enablement, not certification. Keep it simple. Don't add grading, check scripts, leaderboards, provisioning tools or extra automation unless an issue asks for it. Each lab ends with a plain-text "You should see…" check, and facilitators have an answer key.
- Every UI step must match current GitHub Docs; link the docs page in References. Mark preview features as preview.
- Don't hard-code org or user names. Use placeholders like <your-org> and <your-repo>. Teams that a lab creates use fixed `burrow-` names, such as `burrow-bypass-reviewers`.
- Link to the GitHub Skills exercises (introduction-to-secret-scanning, introduction-to-codeql, secure-repository-supply-chain, secure-code-game). Don't copy their content into this repo.

## The Burrow sample app
- Burrow is a fictional booking site where hamsters book stays in other hamsters' burrows. It's deliberately silly so people focus on the security tools, not the business domain.
- Never name or reference any real booking, rental or travel company, and don't borrow their product or feature names, in code, docs, seed data or comments.
- Humor goes in the app only: names, seed data and UI copy. Lab and facilitator guides use plain prose and official GitHub terminology, with no Burrow jokes, story lines or themed metaphors.
- Keep the app small (about 10 routes). Don't add features that no lab uses.

## Code and repo rules
- Burrow is intentionally vulnerable. Don't fix seeded issues. Every seeded issue must appear in the facilitator answer keys (see `burrow-app.instructions.md`).
- Never add a real or active secret. Seeded secrets are added by a human maintainer; agents never add or replace them.
- Workflows in `.github/workflows/` are copied into learner repos. When adding maintenance workflows, consider whether their triggers will run in learner copies and consume Actions minutes. Learners create lab workflows during the lab, or the template ships them with only `workflow_dispatch`.
- Python 3.12 for the sample app; keep dependencies minimal except the intentionally outdated pins.
- Burrow is code to scan, not an app to run. `create_app()` refuses to start without an instance folder, so `flask run` fails on purpose. Don't fix that, and don't add a launcher, `wsgi.py`, run script or container image.
- No lab or facilitator step runs Burrow or installs `app/requirements.txt`, on a person's computer or in a codespace. Explain attacks with **Show paths**. To check a fix, use code scanning and the tests, which run on GitHub Actions in M6.
- Maintainers and agents run `app/tests/test_burrow.py` only in a disposable environment. Keep `requirements.txt` as the only dependency manifest, and don't add other package managers or override pip's configured package index.
- Learner text: plain, short, one action per numbered step.
- The guides are also a GitHub Pages site (see `pages.instructions.md`). Don't add front matter to content files; set nav titles and order in `_config.yml`. Wrap any double-brace or brace-percent text in a raw block hidden in HTML comments, as in M5 Lab 3.
