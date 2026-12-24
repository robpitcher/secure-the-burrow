# M3: Supply chain: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction | 5 | Every learner has the admin role on `<your-repo>`, Actions is enabled, and private or internal copies have GitHub Code Security. |
| Lab 1 | 10 | Learners see Dependabot alerts for Flask, Werkzeug, Jinja2 and Pillow, and at least one open, unmerged pull request from `dependabot`. |
| Lab 2 | 5 | `.github/dependabot.yml` is on the default branch, the **Dependabot** tab lists pip, and a grouped pull request appears. |
| Lab 3 | 10 | The custom rule is enabled, and one Werkzeug alert shows as auto-dismissed. |
| Lab 4 | 20 | The ruleset is active, and the `requests` pull request has a failing `dependency-review` check and can't merge. |
| Lab 5 | 5 | Each learner has the SPDX JSON file and can find Pillow 10.1.0 in it. |
| Debrief | 5 | Learners can say which tool acts on the default branch, which acts on a pull request, and which reports outward. |

Total: 60 minutes.

If Dependabot jobs or Actions checks are still queued at the end of a lab's time slot, show the result on your [prepared demo copy](#demo-mode-shortcuts).

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- **Introduction.**
  - Burrow's own code is small. Most of what it ships is third-party packages, pinned in `app/requirements.txt`.
  - This module covers four moments: what's already on the default branch (alerts), fixing it (security updates), staying current (version updates), and stopping new risk at the pull request (dependency review).
  - The SBOM then tells others what's inside.
  - The dependency graph sits under all of them.
  - Dependabot alerts work in every repository, but custom auto-triage rules and the dependency review action need GitHub Code Security in private or internal repositories.
- **Lab 1.**
  - Turning on alerts turns on the dependency graph.
  - Point out that Pillow carries most of the alerts and all of the critical ones.
  - PyYAML has none, yet Burrow still has a YAML risk: it comes from Burrow's own code, which CodeQL found in M2: Code Security.
  - Say it twice: don't merge the security-update pull requests. Labs 3 to 5 need the alerts to stay open.
- **Lab 2.**
  - Security updates ignore the schedule. Version updates follow it, and they wait three days after a release by default (the cooldown).
  - `applies-to: version-updates` keeps this group away from security updates. Grouped security updates are a separate setting, which this module doesn't use.
  - Major updates can break APIs, so they still arrive as their own pull requests.
  - The template ships no `dependabot.yml` on purpose. Learners commit it to their own copy.
- **Lab 3.**
  - Custom auto-triage rules are in public preview, with up to 10 for a repository.
  - The development-scoped preset targets npm only, so it doesn't touch Burrow's pip alerts.
  - A dismissal rule needs a decision behind it. Here the decision is "Burrow doesn't set `__Host-` cookies".
  - Match the advisory by GHSA ID. Package name capitalization can differ across alerts, and matching only on low severity would dismiss Flask's alert too.
  - Rules apply to current and future alerts.
  - Dismissal rules act before pull request rules.
  - The **Open a pull request to resolve this alert** action only works when security updates are off, and Lab 1 turned them on.
  - An auto-dismissed alert can reopen if its metadata changes.
- **Lab 4.**
  - Dependency review compares the dependency graph of the base branch and the pull request.
  - The action fails when an added package has an advisory at or above `fail-on-severity`.
  - The ruleset makes the check required. The required check name is the job name, `dependency-review`, not the workflow name.
  - Learners add the workflow through a pull request so the check runs once and passes before they require it.
  - The ruleset's bypass list is empty by default, so it blocks admins too.
  - The guide uses `actions/dependency-review-action@v5`. The GitHub Docs example still shows `@v4`.
- **Lab 5.**
  - The SBOM is the dependency graph exported in the SPDX format.
  - It comes from the default branch, so the unmerged `requests` change isn't in it.
  - For automation, the REST API now has an asynchronous pair: request generation (`generate-report`), then poll the fetch endpoint (`fetch-report`) until it returns a redirect.
  - Reports are kept for up to a week.
  - The older single-call endpoint closed after November 13, 2026.
- **Debrief.**
  - Ask: "Which of today's tools would stop the next vulnerable package from landing?" (Dependency review.)
  - Then ask: "Which alert would you be comfortable auto-dismissing in your own repositories, and who would sign off?"

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

Counts below are from the GitHub Advisory Database on 2026-12-17. They grow as advisories are published, so confirm them during the dry run. They were rechecked on 2026-12-18 with the same totals.

To recheck a package, run this command. The `affects` value is case-sensitive, and some advisories use a different casing of the package name, so query both (for example `Pillow` and `pillow`) and add the results.

```shell
gh api "/advisories?ecosystem=pip&affects=<package>@<version>&per_page=100" --jq '.[] | "\(.ghsa_id) \(.severity)"'
```

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | Dependabot alerts on `app/requirements.txt`, about 70 in total: 5 critical, 35 high, 28 medium, 2 low.<br>Flask 2.2.2: 2, including GHSA-m2qf-hxjv-5gpq (high) and GHSA-68rp-wp8r-4726 (low).<br>Werkzeug 2.2.2: 10, including GHSA-2g68-c3qc-8985 and GHSA-xg9f-g7g7-2323 (high), and GHSA-px8h-6qxv-m22q (low).<br>Jinja2 3.1.2: 5 (medium), including GHSA-h5c8-rqwp-cp95.<br>Pillow 10.1.0: 53, including GHSA-3f63-hfp8-52jq (critical). | **Security and quality** tab, then **Dependabot**, then **Vulnerabilities**.<br>Filter with `package:<name>` or `severity:<level>`. |
| 1 | PyYAML 6.0.2 has no alert.<br>Burrow's YAML risk comes from its code, which CodeQL finds in M2: Code Security. | Compare with the [M2: Code Security answer key](../02-code-security/facilitator.md#answer-key). |
| 1 | Security-update pull requests from `dependabot` with the `dependencies` label, about one per vulnerable package: Flask, Werkzeug, Jinja2 and Pillow.<br>Each moves the package to a fixed version.<br>An alert whose update fails shows an error instead.<br>Confirm the exact count in the dry run. | **Pull requests** tab.<br>On an alert, the linked pull request or the error. |
| 2 | **Dependabot** tab lists pip with `app/requirements.txt` and a last-checked time.<br>One pull request with `burrow-pip-minor-and-patch` in its title bundles the minor and patch updates.<br>Major updates get their own pull requests, likely for Flask, Werkzeug and Pillow.<br>Exact versions depend on the releases on the day, so confirm them in the dry run. | **Insights**, then **Dependency graph**, then **Dependabot**, then **Recent update jobs** and **view logs**.<br>**Pull requests** tab. |
| 3 | GitHub presets:<br>`Dismiss low impact issues for development-scoped dependencies` targets npm only, so it changes nothing for Burrow. It's on by default for public repositories and opt-in for private ones.<br>`Dismiss package malware alerts` is off by default.<br>Leave both as they are. | **Settings**, **Advanced Security**, then **Dependabot auto-triage rules**. |
| 3 | The custom rule (GHSA ID `GHSA-px8h-6qxv-m22q`, dismiss indefinitely) auto-dismisses 1 alert: "Incorrect parsing of nameless cookies leads to `__Host-` cookies bypass".<br>Open `severity:low` alerts drop from 2 to 1.<br>Flask's GHSA-68rp-wp8r-4726 stays open. | **Closed**, then **Closed as**, then **Auto-dismissed**. |
| 4 | The workflow pull request passes `dependency-review`: the two actions it adds have no advisories. | **Checks** tab on that pull request. |
| 4 | At time of writing (2026-12-18), `requests==2.19.1` is affected by GHSA-x84v-xcm2-53pg (high, CVE-2018-18074, "Insufficiently Protected Credentials in Requests", fixed in 2.20.0). That fails `fail-on-severity: high`.<br>It also has 4 medium advisories that don't fail the check on their own: GHSA-j8r2-6x86-q33q, GHSA-9wx4-h78v-vm56, GHSA-9hjg-9r4m-mvj7 and GHSA-gc5v-m9x4-r6x2.<br>The merge box shows the required check failed, and the pull request can't merge. | **Checks** tab and the job summary.<br>The merge box.<br>Recheck with the command above, using lowercase `requests`. |
| 4 | If the dependency graph resolves `requests`' own dependencies for the pull request branch, the summary may also list urllib3 1.23 (6 high, 6 medium) and idna 2.7 (2 medium).<br>The check fails either way. | **Checks** tab and the job summary. |
| 5 | The SBOM is an SPDX JSON file built from the default branch.<br>It lists Flask 2.2.2, Werkzeug 2.2.2, Jinja2 3.1.2, Pillow 10.1.0 and PyYAML 6.0.2, plus `actions/checkout` and `actions/dependency-review-action` from the Lab 4 workflow, and actions from any other workflows in `<your-repo>`.<br>It doesn't list `requests`.<br>It may also list the packages that Burrow's pip packages depend on, because pip supports Dependabot graph jobs. | **Insights**, then **Dependency graph**.<br>Search `ecosystem:pip`, then compare with the exported file. |
| 5 | The dependency graph and the SBOM may also list the NuGet package `Microsoft.Data.Sqlite` 10.0.16 from the optional C# API in `app-csharp/BurrowApi.csproj`.<br>At time of writing it has no advisories, so it has no Dependabot alert. | **Insights**, then **Dependency graph**, then search `ecosystem:nuget`.<br>Recheck with the command above, using `ecosystem=nuget`. |

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| `package:pillow` finds nothing. | The package name casing in the alert differs. | Try `package:Pillow`, or use the package filter dropdown menu. |
| No Dependabot pull requests after Lab 1 or Lab 2. | Dependabot jobs take a few minutes, or an update failed. | Wait, then check **Insights**, **Dependency graph**, **Dependabot**, **Recent update jobs** and **view logs**.<br>A failed security update shows an error on its alert. |
| A learner merged a security-update pull request. | Merging fixes the package, so its alerts close as fixed. | Fine for Lab 1.<br>If it was the Werkzeug one, Lab 3 has no low-severity Werkzeug alert to dismiss, so show Lab 3 on your demo copy. |
| A version-update pull request overlaps a security-update pull request. | Both update types can touch the same package. | Expected. Don't merge either one. |
| A learner clicked **Enable** next to "Dependabot version updates" in Settings instead. | That button opens a basic `dependabot.yml` in the editor.<br>The docs don't say how it commits. | Replace the contents with the guide's snippet, then commit to the default branch.<br>Confirm the button's commit flow in the dry run. |
| The rule did not dismiss the Werkzeug cookie alert. | The rule targets a package name rather than the advisory ID, or the ID is incorrect. | Set "GHSA ID" to `GHSA-px8h-6qxv-m22q` and remove any package name filter. |
| **Open a pull request to resolve this alert** is unavailable. | Dependabot security updates are on, or dismiss indefinitely is selected. | Expected. Use **Dismiss alerts**. |
| **New rule** is missing or disabled. | The copy is private or internal without GitHub Code Security, or it already has 10 custom rules. | Turn on GitHub Code Security for the copy, or delete an unused rule. |
| The commit dialog's branch options don't match the guide. | The docs describe the choice but don't print the option labels. | Commit directly to the default branch for Lab 2. For Lab 4, create a new branch and start a pull request. Confirm the labels in the dry run. |
| **Rulesets** isn't where the guide says. | The docs say "click **Rulesets**, then click **Rulesets**" under "Code, planning, and automation". | Expand the group, then click the inner **Rulesets**. Confirm in the dry run. |
| There's no option to include the default branch after **Add a target**. | The docs don't print that option's label. | Choose the option that includes the default branch, or include by pattern with your default branch name. Confirm the label in the dry run. |
| The status checks rule isn't labeled **Require status checks before merging**. | GitHub Docs also call it **Require status checks to pass before merging**. | Select the status checks rule. Confirm the label in the dry run. |
| `dependency-review` isn't suggested, or the check stays "Expected". | The check hasn't completed successfully recently, or the name doesn't match the job name. | Type `dependency-review` exactly, then click the plus icon.<br>Make sure the workflow pull request ran and was merged.<br>In the dry run, confirm how recent a successful run must be for the check to be suggested. |
| The workflow doesn't run on the pull request. | Actions is disabled for the copy. | In **Settings**, turn on Actions, then push a new commit to the pull request branch. |
| The dependency review job fails with an error, not a vulnerability. | The dependency graph is off, or the copy is private or internal without GitHub Code Security. | Finish Lab 1, or turn on GitHub Code Security. |
| The pull request tab is labeled **Files** instead of **Files changed**. | GitHub Docs use both labels. | Click either one. Confirm the label in the dry run. |
| Learners can't commit to the default branch after Lab 4, in this module or a later one. | The ruleset requires the check, and its bypass list is empty, so it blocks admins too. | Use pull requests, or set the ruleset's enforcement status to **Disabled** after the module. |
| A script calling `GET /repos/<your-org>/<your-repo>/dependency-graph/sbom` fails. | That single-call endpoint closed after November 13, 2026. | Use `generate-report`, then `fetch-report`. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Prepare a demo copy of the template at least an hour before the session:
  - Run Labs 1 and 2 so that alerts and Dependabot pull requests exist.
  - Merge the Lab 4 workflow pull request so that `dependency-review` has a recent successful run.
- Show live:
  - The alert list with `package:` filters.
  - The custom rule and the **Auto-dismissed** filter.
  - The ruleset.
  - The failing `requests` pull request.
  - **Export SBOM**.
- If time is short, skip the learners' Lab 2 and show the grouped pull request on the demo copy.
- Clean up each copy after the module (repository scope, `<your-repo>` only):
  - Set the `Require dependency review` ruleset to **Disabled**, or delete it, if later modules commit to the default branch.
  - Delete the custom rule: open it under "Repository rules", then under "Danger Zone" click **Delete rule** and confirm.
  - Close the `requests` pull request and delete its branch.
  - Optionally close the Dependabot pull requests, or delete `.github/dependabot.yml` to stop version updates.

</details>
