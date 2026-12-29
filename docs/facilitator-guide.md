# Facilitator guide

## Before

- Pick the modules for the delivery from the [module catalog](../README.md#modules) and review the [organization checklist](org-setup-checklist.md).
- Open the selected module's `facilitator.md` for timings, expected results and common snags.
- Rehearse on a fresh sandbox copy shortly before each delivery. The GitHub UI and CodeQL results change over time, so check each step and the answer key against what you see. Recheck preview features, such as model packs in M5: CodeQL deep dive, every time.
- If the organization doesn't allow Codespaces, plan for local VS Code with the dev container. M5: CodeQL deep dive also works with a local VS Code and the CodeQL extension.
- Don't run Burrow, even for a demo. It's intentionally vulnerable and refuses to start as an app. Use **Show paths** on an alert to explain how an attack would work.

## During

**Lab mode:** Learners work in their own copies and compare results with each "You should see..." checkpoint. The facilitator handles organization-owner steps, such as security configurations, custom properties, delegated bypass reviewers, campaigns and the audit log. Each module marks these steps as facilitator-led.

**Demo mode:** Use a prepared facilitator copy. Show the same checkpoints and follow the module's demo shortcuts.

**Optional agentic autofix demo:** Learners use classic Copilot Autofix in M2: Code Security and M6: Security campaign hack. If your organization has agentic autofix enabled, you can show it as a demo. See the [M2: Code Security facilitator notes](../modules/02-code-security/facilitator.md). It uses AI credits and Actions minutes.

## Share the guides as a website (optional)

The repository is also a GitHub Pages site with a sidebar and search. Pages builds it from the Markdown, so there's nothing extra to maintain. The site shows the learner guides and the organization checklist only. This guide and each module's `facilitator.md`, which hold the answer keys, stay in the repository.

1. In your copy, click **Settings**.
2. In the "Code, planning, and automation" section of the sidebar, click **Pages**.
3. Under "Build and deployment", under "Source", select **Deploy from a branch**.
4. Select `main` and `/ (root)`.
5. Click **Save**.
6. If your organization uses GitHub Enterprise Cloud without Enterprise Managed Users, choose who can see the site under "Visibility". With Enterprise Managed Users, the site is always private to enterprise members, so skip this step.

After a few minutes, the page shows the site's URL. See [Configuring a publishing source for your GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), [Changing the visibility of your GitHub Pages site](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/changing-the-visibility-of-your-github-pages-site) and [About privately published GitHub Pages sites](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites).

## After

- Review outcomes, note discrepancies and agree on the next module.
- Follow the organization's cleanup policy for workshop repositories and codespaces.
- Undo organization-wide workshop settings using each module's cleanup notes, for example the default configuration in M4: Rollout at scale and the squad repositories in M6: Security campaign hack.
