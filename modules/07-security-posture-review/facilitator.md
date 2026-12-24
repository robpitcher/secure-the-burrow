# M7: Security posture review: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

**Duration:** -- (not confirmed until the first dry run). The segment minutes below are estimates.

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction | 5 | Every learner can open the **Security and quality** tab for `<your-org>` and sees the **Overview** dashboard with data. |
| Lab 1 | 10 | Learners can name the repositories where push protection isn't enabled. |
| Lab 2 | 15 | Learners read open critical and high alerts by tool, the average age, and the Risk view's critical repositories. |
| Lab 3 | 10 | Learners read mean time to remediate and net resolve rate, and can state the limits. |
| Lab 4 | 15 | Learners find the bypasses from M1: Secret Protection on the Detection tab, in the secret scanning report and in the bypass requests list. You show the audit log. |
| Lab 5 | 10 | Each learner has three CSV files: Overview, Risk and Coverage. Learners with write access only have no Coverage view, so they have two. |
| Lab 6 | 20 | Each learner has a filled-in quarterly review with a target, an owner and a date per row. |
| Debrief | 5 | Learners agree on one target and the next review date. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- **Introduction.**
  - The earlier modules (M1–M6) created alerts in Burrow, the booking site where hamsters book stays in other hamsters' burrows.
  - This module steps back from single alerts and asks the leadership questions: are we covered, how much risk is open, how fast do we fix it, and who is skipping the guard rails?
  - Learners only read data and change no settings in `<your-org>`.
  - The one optional exception is yours: assigning the security manager role to a workshop team (see Owner-only steps) is an organization change to undo after the module.
- **Lab 1.**
  - Coverage comes first, because every other number only counts repositories where the feature is on.
  - A repository with no alerts may simply have no scanning.
  - Push protection is the coverage gap to look at first, because it stops new leaks.
- **Lab 2.**
  - The dashboard counts only security severities (critical, high, medium, low) on the default branch, and only default alerts.
  - CodeQL quality results (error, warning, note), generic secrets and secrets in ignored directories don't appear. That's why the dashboard total can be lower than the sum of the alert pages.
  - Use the Risk view to answer "which repositories?", and Overview to answer "how much, and how old?".
- **Lab 3.** Say the limits out loud:
  - Age and time to remediate are averages, with no per-severity breakdown. Filtering to one severity is the only way to get a number per severity.
  - Time to remediate leaves out only alerts closed as false positive.
  - "Won't fix" and "used in tests" dismissals count as remediated. In this workshop, the bypasses from M1: Secret Protection, closed as used in tests, are near zero days old, so they can pull the average down.
  - Reopened alerts keep their original creation date.
  - Net resolve rate compares two different groups of alerts: the ones closed in the period and the ones created in the period.
  - Ask the room: "Would you put this number in front of your board without the dismissal reasons?"
- **Lab 4.**
  - A bypass isn't a failure. A trend of bypasses is a signal.
  - The "Secrets bypassed or blocked" chart gives the ratio.
  - The secret scanning report (public preview) shows which secret types and repositories drive it.
  - The bypass requests list shows who approved what.
  - Show the audit log (organization owners only, organization scope, read-only):
    1. In `<your-org>`, click **Settings**.
    2. In the "Archive" section of the sidebar, click **Logs**, then click **Audit log**.
    3. To show the bypasses from M1: Secret Protection, Lab 3, search for:

       ```text
       action:secret_scanning_push_protection.bypass
       ```

    4. To show the requests, approvals and denials from M1: Secret Protection, Lab 4, search for:

       ```text
       action:secret_scanning_push_protection_request
       ```

    5. Point out that the audit log keeps 180 days of events and shows the last three months by default. Use the `created` qualifier for older events.
- **Owner-only steps.**
  - This module needs no owner-only step except the audit log.
  - If learners don't have the security manager role, they see only the repositories they administer.
  - For a full view, either drive the labs on the projector, or assign the security manager role to a workshop team for the session, as in M4: Rollout at scale, Lab 1 (organization scope).
  - When the session ends, remove the security manager role assignment from the workshop team.
  - Only owners, security managers and bypass list members can review bypass requests. Don't approve or deny requests in this module.
- **Lab 5.**
  - A CSV is a snapshot. The dashboard is recalculated as alerts change, so last quarter's chart may not match last quarter's slide.
  - Export on the review date and keep the file.
  - For compliance-grade history, GitHub Docs point to the audit log.
  - The docs don't list a CSV export for campaigns or the secret scanning report, so copy those numbers by hand.
  - Remind learners to delete the CSV files after the workshop, or store them in an approved place.
- **Lab 6.**
  - Targets and the template are workshop content, not a GitHub feature.
  - Keep targets few and owned: one owner per action, and a date.
  - Good targets are about coverage and age, not raw alert counts. Alert counts go up when you add scanning, which is a good thing.
- **Debrief.**
  - Ask each learner for one target they would set next quarter, and who would own it.
  - If this is the day-two readout for M6: Security campaign hack, compare squads with `props.squad:<squad-name>` on Overview (public preview), then show campaign progress.

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

These results assume a workshop org where learners finished the earlier modules (M1–M6) on their own copies.

- Alert counts change as advisories are published and CodeQL releases change, so confirm them during the dry run.
- CodeQL severities are from the CodeQL query help (security severity score) at time of writing.

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | Learner copies and squad repositories from M6: Security campaign hack show secret scanning alerts, push protection, Dependabot alerts and code scanning as enabled.<br>Dependabot security updates are enabled where M3: Supply chain or an M4: Rollout at scale configuration turned them on.<br>"No configuration" means settings are managed individually. Detaching a configuration leaves the existing settings unchanged.<br>"Pull request alerts" shows as enabled only on copies where code scanning analyzed the test pull request from M2: Code Security, Lab 4. | In **Coverage**, click **NUMBER not enabled** for each feature. Don't infer the result from the configuration status. |
| 2 | Dependabot, per copy: at least one critical alert (Pillow GHSA-3f63-hfp8-52jq) and several high alerts (Flask GHSA-m2qf-hxjv-5gpq, Werkzeug GHSA-2g68-c3qc-8985 and GHSA-xg9f-g7g7-2323), unless M3: Supply chain updated those packages.<br>About 70 Dependabot alerts in total per copy before fixes.<br>Jinja2 alerts are medium. | Overview, Detection tab, `tool:dependabot severity:critical,high`.<br>The "Advisories" tab of the impact analysis table lists the top advisories. |
| 2 | CodeQL, per copy: critical `py/unsafe-deserialization` and `py/command-line-injection` (9.8), high `py/sql-injection` (8.8), `py/reflective-xss` (7.8) and `py/path-injection` (7.5), unless fixed or dismissed in M2: Code Security.<br>The `legacy_stash()` `py/sql-injection` alert appears while `app/vendor/` is analyzed.<br>C# alerts from `app-csharp/` appear if C# analysis is on. | Overview, `tool:codeql severity:critical,high`.<br>The "SAST vulnerabilities" tab lists the top rules. |
| 2 | Secret scanning, per copy: two open Burrow internal token alerts (from M1: Secret Protection, Lab 2), plus any M1: Secret Protection, Lab 3 bypass alerts left open with **I'll fix it later**.<br>The SeedPay **GitHub Personal Access Token** alert is closed as revoked after M1: Secret Protection, Lab 1. | Overview, `tool:secret-scanning`.<br>Cross-check on each copy's **Secret scanning** alert list. |
| 2 | The Risk view lists every copy that still has a critical alert.<br>The "Repositories" tab on Overview ranks the copies by open alerts with a severity breakdown. | **Risk** view, then click the critical count in the header. |
| 3 | Closed alerts include the SeedPay alert (revoked, M1: Secret Protection), the M1: Secret Protection, Lab 3 bypass alerts (used in tests), fixes and dismissals from M2: Code Security, Dependabot updates from M3: Supply chain and campaign fixes from M6: Security campaign hack.<br>Mean time to remediate is hours or days.<br>Net resolve rate is usually well below 100%, because every seeded alert was created during the workshop window.<br>Alerts dismissed as false positive don't count toward mean time to remediate. | Overview, **Remediation** tab.<br>Change the date picker and the `severity:` filter to show how the numbers move. |
| 4 | **Bypassed** shows at least one secret per learner who completed M1: Secret Protection, Lab 3.<br>**Successfully blocked** is total blocked minus bypassed, so it includes pushes that were fixed instead of bypassed, such as a denied M1: Secret Protection, Lab 4 request.<br>`secret-scanning.bypassed:true` shows the M1: Secret Protection, Lab 3 alerts, and should also show pushes approved in M1: Secret Protection, Lab 4 (confirm in the dry run).<br>The secret scanning report lists the Burrow internal token type.<br>The bypass requests list shows M1: Secret Protection, Lab 4 requests as Completed (approved and pushed), Denied or Expired (after 7 days). | Overview, Detection tab, then **View details**.<br>**Requests** → **Push protection bypass**, then the **All statuses** dropdown menu.<br>Audit log: `action:secret_scanning_push_protection.bypass` and `action:secret_scanning_push_protection_request`. |
| 5 | Three CSV files download, each with a confirmation banner.<br>The Overview export also sends an email with a link.<br>Each file matches the filters applied when it was exported.<br>The "Teams" column lists up to 20 teams per repository.<br>The Coverage CSV also has a column for AI Scan for pull requests. | Open each file and compare a row with the view. |
| 6 | A filled-in template with current values, targets, exceptions, actions with one owner each, and a next review date.<br>Example targets: push protection on every repository; no critical alert older than 30 days; bypasses trending down quarter on quarter. These are examples, not GitHub recommendations. | Ask two learners to read out one target and its owner. |
| M6: Security campaign hack readout | For each squad, `props.squad:<squad-name>` shows that squad's open and closed alerts and time to remediate.<br>The **Campaigns** view shows campaign progress. | Overview with the `props.` filter (public preview).<br>On Risk and Coverage, use `repo:burrow-squad-<squad-name>`. |

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| Overview shows no data or all zeros. | No alerts exist yet, the date range is too short, or the features aren't enabled. | Widen the date picker.<br>Check Lab 1 coverage.<br>Run this module at least after M1: Secret Protection, M2: Code Security and M3: Supply chain, or use demo mode. |
| **Coverage** is missing from the sidebar. | The learner has write access only. Write access gives Overview and Risk data, but no Coverage view. | Drive Lab 1 on the projector, or give the workshop team the security manager role for the session (see Talk track). |
| A learner sees only their own copies. | Repository admins see only the repositories they administer. | This is expected. Compare across copies on the projector. |
| Dashboard totals are lower than the alert pages. | The dashboard counts only security severities on the default branch, and only default alerts.<br>Generic secrets and secrets in ignored directories are left out.<br>Members also see at most the 3,000 most recently updated repositories. | Explain the scope.<br>Use the alert pages for exact counts per repository. |
| Secret scanning alerts disappear when `severity:` is applied. | Secret scanning alerts may not carry a security severity on the dashboard. | Read secret scanning with `tool:secret-scanning` and no severity filter.<br>Confirm the behavior in the dry run. |
| Numbers changed since the last review. | Dashboard data is recalculated as alerts change, and repository filters use each repository's current state, such as archived. | Use the CSV exported on the review date.<br>Use the audit log for compliance history. |
| The secret scanning report under "Insights" looks different or is missing. | The page is in public preview and subject to change. | Use the "Secrets bypassed or blocked" chart on the Detection tab.<br>Confirm the page in the dry run. |
| `props.squad` isn't accepted, or has no effect. | `props.` filters work only on the organization-level Overview and are in public preview.<br>The `squad` property may not be set on a repository. | Use `repo:burrow-squad-<squad-name>` on Risk and Coverage.<br>Check the property values from the M6: Security campaign hack setup. |
| **Push protection bypass** is missing or empty. | Delegated bypass wasn't turned on in M1: Secret Protection, Lab 4, or the learner isn't a bypass reviewer. | Expected if M1: Secret Protection, Lab 4 was skipped.<br>Show the list on the projector. |
| Bypass requests show as Expired. | Requests are valid for 7 days. | Expected. Expired requests still count as a trend. |
| No email after exporting. | Only the Overview export sends an email, and it can take a few minutes. | Use the downloaded file. Check the spam folder. |
| The label to filter by feature in the Coverage header doesn't match "NUMBER not enabled", or the push protection column has a different name. | GitHub Docs describe the link as **NUMBER not enabled** but don't name each feature column. | Confirm the column names and link text in the dry run. |
| **Enablement** isn't under "Insights" in the sidebar. | The docs wording may not match the current sidebar label. | Skip the optional Lab 1 step. Confirm the label in the dry run. |
| The Risk view header doesn't show a link such as **1 critical**. | The docs give this only as an example. | Use the per-feature **NUMBER affected** links instead. Confirm the header in the dry run. |
| The date picker has no "last 30 days" option. | The docs don't list the date picker presets. | Pick the closest range that covers the workshop. Confirm the presets in the dry run. |
| **View details** on the "Secrets bypassed or blocked" chart opens a different page from **Insights** → **Secret scanning**. | The docs call the target "the secret scanning report" without naming the sidebar item. | Use the sidebar path in Lab 4. Confirm both in the dry run. |
| The status dropdown doesn't list **Denied** or **Expired** by those names. | The docs list the statuses in a table, not as dropdown labels. | Use the statuses the dropdown shows. Confirm the labels in the dry run. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Run M1: Secret Protection, M2: Code Security and M3: Supply chain in a demo copy at least a few days before the session, and close some alerts on different days. The charts then show a trend instead of a single spike.
- Before the session, open browser tabs for: **Coverage** filtered to push protection not enabled; **Overview** Detection tab with `severity:critical,high`; the **Remediation** tab; the secret scanning report under "Insights"; **Requests** → **Push protection bypass**; and the audit log search for `action:secret_scanning_push_protection.bypass`. Show each tab live as its checkpoint.
- Export the three CSV files the day before, in case export or email is slow. Show one live.
- Prepare a filled-in quarterly review for the demo copy. In Lab 6, show it first, then let learners fill in their own.
- For a leadership audience without security overview access, run every lab on the projector and have learners fill in only the Lab 6 template.

</details>
