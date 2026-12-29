# Workshop organization checklist

Work through this list before the workshop. Each module's `facilitator.md` has the detailed owner steps and cleanup.

## Every module

- [ ] Confirm the sandbox organization, `<your-org>`, and who can create private repository copies of this template.
- [ ] Confirm the security products. `<your-org>` needs either GitHub Secret Protection and GitHub Code Security as separate products, or the GitHub Advanced Security bundle. The settings pages show different names and order for each, so check which one your learners will see. See [About GitHub Advanced Security](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security).
- [ ] Make sure there are enough licenses for every learner who commits to a private or internal copy.
- [ ] Identify the organization owner, repository admins and participating teams.
- [ ] Allow GitHub Actions in learner copies. Code scanning default setup, CodeQL workflows, dependency review and the M6: Security campaign hack tests run on Actions.
- [ ] Check Codespaces access and billing for the organization, or arrange local VS Code with the dev container on an x64 or arm64 Docker host.
- [ ] Open a fresh copy and confirm the [environment checks](../README.md#set-up-your-environment).

## Per module

| Module | Roles | Settings and licenses | Preview features |
| --- | --- | --- | --- |
| [M1: Secret Protection](../modules/01-secret-protection/README.md) | Learners: admin on their copy, and not an owner or security manager, because those roles can always bypass push protection.<br>Facilitator: owner, for the reviewer team and the audit log. | Secret Protection.<br>A reviewer team, `burrow-bypass-reviewers`, for delegated bypass in Lab 4. | None |
| [M2: Code Security](../modules/02-code-security/README.md) | Learners: admin on their copy. | Code Security, and Actions.<br>Copilot Autofix is on unless an admin turned it off.<br>Optional **Watch and fix** in Lab 3: needs a paid Copilot plan with Copilot in the cloud and the repository's **Enable automations** Copilot policy; uses AI credits.<br>Optional agentic autofix demo: uses AI credits and Actions minutes. | None |
| [M3: Supply chain](../modules/03-supply-chain/README.md) | Learners: admin on their copy. | Code Security for custom auto-triage rules and dependency review on private or internal copies.<br>Actions for dependency review. | Custom auto-triage rules. |
| [M4: Rollout at scale](../modules/04-rollout-at-scale/README.md) | Organization owner: runs Lab 1 to create the team and sandbox repositories, assign the security manager role and create custom properties. The facilitator doesn't need to be an owner.<br>Learners: added to `burrow-security-managers` in Lab 1. | Secret Protection and Code Security, or the bundle.<br>A sandbox set of three to five repositories, created in Lab 1. | `props.` filters in security overview. |
| [M5: CodeQL deep dive](../modules/05-codeql-deep-dive/README.md) | Learners: admin on their copy, and allowed to create private repositories and packages in `<your-org>`. | Code Security, and Actions.<br>Classic personal access tokens allowed for Lab 6's short-lived `write:packages` token.<br>The CodeQL CLI and the VS Code CodeQL extension come with the dev container. | Model packs.<br>The Python data extension format and the model editor are beta. |
| [M6: Security campaign hack](../modules/06-security-campaign-hack/README.md) | Facilitator: owner, to create squad repositories, set the `squad` property and run campaigns.<br>Squads: the admin role on their own repository, so they can see secret scanning alerts. | Secret Protection and Code Security, or the bundle.<br>Actions, for the test workflow.<br>One team per squad.<br>Room for one active campaign per squad, plus one for secrets, within the limit of 10.<br>Optional agentic autofix demo: uses AI credits and Actions minutes. | Secret scanning campaigns. |
| [M7: Security posture review](../modules/07-security-posture-review/README.md) | Learners: owner or security manager, to see every repository in security overview. | Secret Protection and Code Security on the workshop repositories, with alerts from earlier modules. | Secret scanning insights. |

## After the workshop

- [ ] Undo organization-wide settings with each module's cleanup steps. Examples:
  - Bypass reviewers (M1: Secret Protection).
  - Default configuration, properties and role assignment (M4: Rollout at scale).
  - Squad repositories and campaigns (M6: Security campaign hack).
- [ ] Remove temporary security manager roles.
- [ ] Follow the organization's policy for workshop repositories and codespaces.
