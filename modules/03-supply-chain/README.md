# M3: Supply chain

**Outcome:** Find vulnerable packages in Burrow, automate dependency updates and triage, block risky dependency changes in pull requests, and export an SBOM.

**Duration:** 60 minutes

**Audience:** Developers, DevOps, AppSec

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Turn on Dependabot alerts and security updates](#lab-1-turn-on-dependabot-alerts-and-security-updates) | Find vulnerable packages and get pull requests that fix them |
| [Lab 2: Group Dependabot version updates](#lab-2-group-dependabot-version-updates) | Keep packages current with fewer pull requests to review |
| [Lab 3: Auto-triage Dependabot alerts](#lab-3-auto-triage-dependabot-alerts) | Dismiss low-risk alerts automatically with rules your team agrees on |
| [Lab 4: Block vulnerable dependencies in pull requests](#lab-4-block-vulnerable-dependencies-in-pull-requests) | Catch a vulnerable package before it merges |
| [Lab 5: Export an SBOM](#lab-5-export-an-sbom) | List every package your app uses, in a file you can share |

## Before you start

- Required role and settings:
  - You have the admin role on `<your-repo>`, your copy of the Burrow template in `<your-org>`.
  - GitHub Actions is enabled for `<your-repo>`. Lab 4 runs a workflow.
  - If `<your-repo>` is private or internal, `<your-org>` has GitHub Code Security. Custom auto-triage rules in Lab 3 and the dependency review action in Lab 4 need it.
- GitHub Skills: [secure-repository-supply-chain](https://github.com/skills/secure-repository-supply-chain). The exercise may use older labels, such as **Security** for the **Security and quality** tab.

## Lab 1: Turn on Dependabot alerts and security updates

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Burrow pins old versions of Flask, Werkzeug, Jinja2 and Pillow in `app/requirements.txt`. Dependabot alerts match your dependency graph against the GitHub Advisory Database. Dependabot security updates then open pull requests that move each vulnerable package to a fixed version.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. To the right of "Dependabot alerts", click **Enable**.
4. To the right of "Dependabot security updates", click **Enable**.
5. Wait a few minutes while Dependabot checks your dependencies.
6. Click the **Security and quality** tab.
7. In the "Findings" section of the sidebar, select the **Dependabot** dropdown menu, then click **Vulnerabilities**. You should see dozens of open alerts on `app/requirements.txt` for Flask, Werkzeug, Jinja2 and Pillow. PyYAML has none.
8. In the search bar, filter the list with:

   ```text
   package:pillow
   ```

   Pillow has the most alerts, including critical ones.
9. Click an alert with critical severity.
10. Read the affected versions, the patched version, and the linked pull request, if there is one. An alert whose update fails shows an error instead of a pull request.
11. Click the **Pull requests** tab. It lists pull requests from `dependabot` with the `dependencies` label.
12. Click a pull request opened by `dependabot`. It moves a vulnerable package to a fixed version.
13. Leave the pull request open. Don't merge it, because later labs need the alerts to stay open.

**You should see…**

- Open Dependabot alerts for Flask, Werkzeug, Jinja2 and Pillow. Turning on alerts also turned on the dependency graph.
- Open, unmerged pull requests from `dependabot`.

</details>

## Lab 2: Group Dependabot version updates

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Security updates only fix packages with known vulnerabilities. Version updates keep every package current, so each future update is small and easy to review. Grouping minor and patch updates into one pull request keeps the review queue short.

1. On the main page of `<your-repo>`, select the **Add file** dropdown menu, then click **Create new file**.
2. In the file name field, type:

   ```text
   .github/dependabot.yml
   ```
3. In the file contents box, paste this configuration:

   ```yaml
   version: 2
   updates:
     - package-ecosystem: "pip"
       directory: "/app"
       schedule:
         interval: "weekly"
       groups:
         burrow-pip-minor-and-patch:
           applies-to: version-updates
           patterns:
             - "*"
           update-types:
             - "minor"
             - "patch"
   ```

4. Click **Commit changes...**.
5. In the "Commit message" field, type:

   ```text
   Add grouped Dependabot version updates
   ```
6. Choose to commit directly to the default branch.
7. Click **Commit changes**.
8. Click the **Insights** tab.
9. In the left sidebar, click **Dependency graph**.
10. Under "Dependency graph", click **Dependabot**. The tab lists pip with `app/requirements.txt` and shows when Dependabot last checked it.
11. To the right of `app/requirements.txt`, click **Recent update jobs**.
12. Click the **Pull requests** tab. After a few minutes, one pull request has `burrow-pip-minor-and-patch` in its title and bundles the minor and patch updates. Major version updates still get their own pull requests.

**You should see…** The grouped pull request and any major version update pull requests are open. Leave these pull requests open too.

</details>

## Lab 3: Auto-triage Dependabot alerts

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Dozens of alerts compete for attention, and some don't apply to how Burrow works. Auto-triage rules dismiss the alerts your team has agreed don't matter, for current alerts and future ones. GitHub presets cover common cases, and custom rules cover yours.

> [!NOTE]
> Custom auto-triage rules are in public preview and subject to change. You can create up to 10 for a repository. The **Open a pull request to resolve this alert** action isn't available in this lab, because Dependabot security updates are on from Lab 1 and already open pull requests for every alert with a patch.

The rule below dismisses the low-severity Werkzeug alert about `__Host-` cookies. Burrow doesn't set `__Host-` cookies, so the team has agreed it doesn't apply. Matching the advisory ID avoids differences in package name capitalization and leaves unrelated low-severity alerts open.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. Click **Dependabot auto-triage rules**.
4. In the "GitHub presets" section, find `Dismiss low impact issues for development-scoped dependencies`.
5. Read the preset's description. It only covers npm development dependencies, so it doesn't change Burrow's pip alerts.
6. Click **New rule**.
7. Under "Rule name", type:

   ```text
   Dismiss the Werkzeug cookie alert
   ```
8. Under "State", select **Enabled**.
9. Under "Target alerts", set "GHSA ID" to:

   ```text
   GHSA-px8h-6qxv-m22q
   ```
10. Under "Rules", select **Dismiss alerts**.
11. Choose to dismiss the alerts indefinitely.
12. Click **Create rule**. Your rule appears under "Repository rules".
13. Click the **Security and quality** tab.
14. In the "Findings" section of the sidebar, select the **Dependabot** dropdown menu, then click **Vulnerabilities**.
15. Click **Closed**.
16. Select **Closed as**, then click **Auto-dismissed**.

**You should see…** The Werkzeug cookie alert is auto-dismissed. Other Werkzeug alerts and Flask's low-severity alert stay open.

</details>

## Lab 4: Block vulnerable dependencies in pull requests

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Alerts tell you about risk that's already on your default branch. Dependency review checks the dependency changes in a pull request before they merge. Making it a required status check blocks pull requests that add a vulnerable dependency.

Add the workflow:

1. On the main page of `<your-repo>`, select the **Add file** dropdown menu, then click **Create new file**.
2. In the file name field, type:

   ```text
   .github/workflows/dependency-review.yml
   ```
3. In the file contents box, paste this workflow:

   ```yaml
   name: 'Dependency Review'
   on: [pull_request]

   permissions:
     contents: read

   jobs:
     dependency-review:
       runs-on: ubuntu-latest
       steps:
         - name: 'Checkout Repository'
           uses: actions/checkout@v6
         - name: Dependency Review
           uses: actions/dependency-review-action@v5
           with:
             fail-on-severity: high
   ```

4. Click **Commit changes...**.
5. In the "Commit message" field, type:

   ```text
   Add dependency review workflow
   ```
6. Choose to create a new branch for this commit and start a pull request.
7. Click **Propose changes**.
8. Click **Create pull request**.
9. Wait for the `dependency-review` check to pass.
10. Click **Merge pull request**.
11. Click **Confirm merge**.

Require the check:

12. Click **Settings**.
13. In the left sidebar, under "Code, planning, and automation", click **Rulesets**.
14. Under **Rulesets**, click **Rulesets**.
15. Click **New ruleset**.
16. Click **New branch ruleset**.
17. Under "Ruleset name", type:

    ```text
    Require dependency review
    ```
18. Change the enforcement status from **Disabled** to **Active**.
19. In the "Target branches" section, click **Add a target**.
20. Select the option to include the default branch.
21. In the "Branch protections" section, select **Require status checks before merging**.
22. In the "Additional settings" section, type this as the status check name:

    ```text
    dependency-review
    ```
23. Click the plus icon to add the check.
24. Click **Create**.

Test the gate:

25. Click the **Code** tab.
26. Open `app/requirements.txt`.
27. Click the pencil icon to edit the file.
28. On a new line at the end of the file, type:

    ```text
    requests==2.19.1
    ```
29. Click **Commit changes...**.
30. In the "Commit message" field, type:

    ```text
    Add requests for burrow reviews
    ```
31. Choose to create a new branch for this commit and start a pull request.
32. Click **Propose changes**.
33. Click **Create pull request**.
34. Wait for the `dependency-review` check to finish.
35. Click the **Checks** tab. The `dependency-review` check fails. Its summary lists `requests` 2.19.1 with at least one high-severity advisory.
36. Click the **Files changed** tab.
37. On the right of the header for `app/requirements.txt`, click the rich diff icon. The rich diff shows `requests` as an added dependency with its vulnerabilities.

**You should see…** The merge box shows that a required check failed, and you can't merge the pull request. Leave the pull request open for the debrief.

</details>

## Lab 5: Export an SBOM

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A software bill of materials (SBOM) lists every package your app depends on, with versions and licenses. Customers and auditors use it to check your software against new advisories without reading your code. GitHub builds the SBOM from the dependency graph in the SPDX format.

1. In `<your-repo>`, click the **Insights** tab.
2. In the left sidebar, click **Dependency graph**.
3. On the **Dependencies** tab, review the list of dependencies.
4. On the top right of the **Dependencies** tab, click **Export SBOM**.
5. Open the downloaded JSON file in a text editor.
6. Search the file for:

   ```text
   pillow
   ```

   Pillow is listed with its pinned version.

**You should see…** An SPDX JSON file that lists:

- Burrow's five pip packages with their pinned versions.
- The two actions from your workflow.
- Possibly the packages that Burrow's pip packages depend on, and `Microsoft.Data.Sqlite` from the optional C# API in `app-csharp/`.

It doesn't list `requests`, because the Lab 4 pull request isn't merged.

To export from a script, use the REST API in two calls. First request a report with `GET /repos/<your-org>/<your-repo>/dependency-graph/sbom/generate-report`. Then poll the returned `sbom_url`, the fetch-report endpoint, until it redirects you to the file. The older single-call SBOM endpoint closed after November 13, 2026.

</details>

## Next step

[M4: Rollout at scale](../04-rollout-at-scale/README.md)

## References

- [Configuring Dependabot alerts](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts)
- [Configuring Dependabot security updates](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates)
- [Viewing and updating Dependabot alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts)
- [Dependabot alert filters](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-alerts-filters)
- [Configuring Dependabot version updates](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates)
- [Dependabot options reference](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference)
- [Listing dependencies configured for version updates](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/list-configured-dependencies)
- [Viewing Dependabot job logs](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/view-dependabot-logs)
- [Dependabot auto-triage rules](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-auto-triage-rules)
- [Using GitHub preset rules to prioritize Dependabot alerts](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/prioritize-with-preset-rules)
- [Customizing auto-triage rules to prioritize Dependabot alerts](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/auto-triage-dependabot-alerts) (public preview)
- [Managing alerts that have been automatically dismissed by a Dependabot auto-triage rule](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/managing-automatically-dismissed-alerts)
- [Dependency review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review)
- [Configuring the dependency review action](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/configure-dependency-review-action)
- [Reviewing dependency changes in a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-dependency-changes-in-a-pull-request)
- [Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)
- [Troubleshooting rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/troubleshooting-rules)
- [Creating new files](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files)
- [Editing files](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)
- [Merging a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request)
- [Exploring the dependencies of a repository](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies)
- [Exporting a software bill of materials for your repository](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/export-dependencies-as-sbom)
- [REST API endpoints for software bill of materials (SBOM)](https://docs.github.com/en/rest/dependency-graph/sboms)

Last verified: 2026-12-22
