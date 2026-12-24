# M7: Security posture review

> [!WARNING]
> 🚧 This module hasn't had its first dry run yet. Some steps or GitHub UI labels may not match. If something differs, open an issue in this repository.

**Outcome:** Use security metrics to set quarterly targets.

**Duration:** --

**Audience:** AppSec leaders, engineering managers

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Coverage](#lab-1-coverage) | Find repositories that are missing security features |
| [Lab 2: Open alerts by severity and age](#lab-2-open-alerts-by-severity-and-age) | See how much risk is open and how long it has been open |
| [Lab 3: Time to remediate](#lab-3-time-to-remediate) | Measure how fast teams close alerts, and know the metric's limits |
| [Lab 4: Bypasses](#lab-4-bypasses) | Spot trends in push protection bypasses |
| [Lab 5: Export CSV](#lab-5-export-csv) | Save this quarter's numbers to compare next quarter |
| [Lab 6: Set targets and a quarterly review](#lab-6-set-targets-and-a-quarterly-review) | Turn the numbers into targets, owners and dates |

## Before you start

- Required role: organization owner or security manager in `<your-org>`.
  - These roles see every repository in every view.
  - With admin access to a repository, you see only that repository in Overview, Risk and Coverage.
  - With write access, you get code scanning and Dependabot data in Overview and Risk, but no Coverage view.
  - Read or triage access gives no access to security overview.
- Bypass requests: reviewing them is for owners, security managers and members of the bypass list. If the **Push protection bypass** page is missing or empty for you, your facilitator will show it.
- Required settings: GitHub Secret Protection and GitHub Code Security are on for the workshop repositories.
- Data: Overview and Risk are empty until alerts exist. Run this module after the earlier modules (M1–M6), or at least after M1: Secret Protection, M2: Code Security and M3: Supply chain, so there are open, closed and bypassed alerts to read.
- Scope:
  - You only read data and change no settings in `<your-org>`.
  - If your facilitator gives your team the optional security manager role, that's an organization change your facilitator undoes after the module.
  - Your only cleanup is deleting the CSV files you download.
- GitHub Skills: none.

All labs start from the same place:

1. On GitHub, go to the main page of `<your-org>`.
2. Under the organization name, click the **Security and quality** tab.

## Lab 1: Coverage

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

You can't fix what you don't scan. Coverage is the first number to check, because every other metric only counts repositories that have the feature turned on.

1. In the sidebar, click **Coverage**.
2. Read the enabled and not-enabled counts for each feature in the page header. Note any feature that isn't enabled on every repository.
   - Your workshop copies show secret scanning, push protection, Dependabot alerts and code scanning as enabled.
   - A repository can have features enabled even if its configuration status is "No configuration". Use **Coverage** to check each feature.
   - "Pull request alerts" shows as enabled only after code scanning has analyzed at least one pull request.
3. For push protection, click **NUMBER not enabled**.
4. Note the repositories in the list. These don't have push protection, so they can still receive pushed secrets.
5. Clear the search box.
6. Use the **Teams** dropdown to choose `<your-team>`.
7. Clear the **Teams** selection.
8. Optional: in the sidebar, under "Insights", click **Enablement** to see how coverage changed over time.

**You should see…** a list of repositories with the status of each feature.

</details>

## Lab 2: Open alerts by severity and age

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Leaders need to know how much risk is open now and how long it has been open. Severity tells you what to fix first. Age tells you whether alerts are being worked or ignored.

1. In the sidebar, click **Overview**.
2. Check that the **Detection** tab is selected.
3. Use the date picker to choose a range that covers the workshop, such as the last 30 days.
4. In the search box, type the following and press Enter:

   ```text
   severity:critical,high
   ```

5. Read the "Open alerts over time" chart. It groups open alerts by severity. Note whether open alerts are rising or falling.
6. Read the "Age of alerts" value. This is the average age of the open alerts that match your filters.
7. Add the following to the search box and press Enter:

   ```text
   tool:dependabot
   ```

   You should see at least one critical alert in each copy, unless it was fixed in M3: Supply chain.

8. Change `tool:dependabot` to the following and press Enter:

   ```text
   tool:codeql
   ```

   You should see critical and high alerts from the seeded Python issues.

9. In the impact analysis table, click the "Repositories" tab. It lists your copies with a severity breakdown.
10. Clear the search box.
11. Type the following and press Enter:

    ```text
    tool:secret-scanning
    ```

12. In the sidebar, click **Risk**.
13. In the page header, click the critical alert count, for example **1 critical**.

A comma inside one filter means OR, so `severity:critical,high` shows both. A space between filters means AND.

**You should see…** the Risk view, listing the repositories that have critical alerts.

These counts can be lower than the alert pages show. The dashboard counts only alerts on the default branch with a security severity (critical, high, medium or low), and only default secret scanning alerts.

</details>

## Lab 3: Time to remediate

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Time to remediate shows whether your teams fix issues fast enough to meet your policy. It is also the easiest metric to misread, so know its limits before you report it.

1. In the sidebar, click **Overview**.
2. Clear the search box.
3. Click the **Remediation** tab.
4. Read the "Closed alerts over time" chart. It shows the alerts that learners fixed or dismissed in the earlier modules (M1–M6), such as the revoked SeedPay token, Copilot Autofix fixes and Dependabot updates.
5. Read the "Mean time to remediate" value. In a workshop, it's measured in hours or days, not weeks.
6. Read the "Net resolve rate" value. A rate above 100% means you closed more than you opened.
7. Look at the "Alert activity graph". Identify the new alerts (green bars), the closed alerts (purple bars) and the net change (blue dotted line).
8. In the search box, type the following and press Enter:

   ```text
   severity:critical
   ```

9. Read the "Mean time to remediate" value again. Note how it differs from the value for all alerts.
10. Change `severity:critical` to the following and press Enter:

    ```text
    severity:high
    ```

11. Read the "Mean time to remediate" value again.

Know these limits:

- "Age of alerts" and "Mean time to remediate" are averages. The dashboard doesn't break them down by severity. To get one number per severity, filter to one severity at a time, as in steps 8-11.
- "Mean time to remediate" counts both fixed and dismissed alerts. It leaves out only alerts closed as false positive. An alert dismissed as "won't fix" still counts as remediated.
- Reopened alerts keep their original creation date, so one reopened alert can raise both averages.
- "Net resolve rate" divides the alerts closed (and still closed) in the period by the alerts created in the period. A rate above 100% means you closed more than you opened. The two groups aren't always the same alerts.

**You should see…** the mean time to remediate for high alerts. The value changes when you change the severity filter.

</details>

## Lab 4: Bypasses

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Every bypass is a secret that someone chose to push past push protection. A rising bypass rate means the control is being ignored or developers need help. Review bypasses as a trend, not one by one.

1. Clear the search box.
2. Click the **Detection** tab.
3. Find the "Secrets bypassed or blocked" chart.
4. Read the **Bypassed** and **Successfully blocked** counts. **Bypassed** should show at least one bypass from M1: Secret Protection, when learners pushed a `BURROW_` test token and chose a bypass reason.
5. Click **View details** to open the secret scanning report. This report is in public preview. It lists the Burrow internal token type and the repositories it came from.
6. Click a repository to see its secret scanning alerts.
7. In the sidebar, click **Overview**.
8. In the search box, type the following and press Enter:

   ```text
   secret-scanning.bypassed:true
   ```

9. In the sidebar, under "Requests", click **Push protection bypass**.
10. Select the **All statuses** dropdown menu.
11. Click **Open**.
12. Change the status to **Denied** or **Expired** to see requests that were turned down or timed out.

You can also open the secret scanning report from the sidebar: under "Insights", click **Secret scanning**. Your facilitator will show the matching audit log events. The audit log is available only to organization owners.

**You should see…** the bypass requests page, listing any requests made in M1: Secret Protection, Lab 4, if your facilitator turned on delegated bypass. Otherwise it's empty.

</details>

## Lab 5: Export CSV

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Leaders often need the numbers in a spreadsheet or a slide. A CSV export keeps a copy of this quarter's numbers, so you can compare them next quarter.

1. In the sidebar, click **Overview**.
2. In the search box, type the following and press Enter:

   ```text
   severity:critical,high
   ```

3. Click **Export CSV** next to the search box. A banner confirms the export. For the Overview export, you also get an email with a link to the file.
4. Open the downloaded file.
5. In the sidebar, click **Risk**.
6. Click **Export CSV**. A banner confirms the export.
7. In the sidebar, click **Coverage**.
8. Click **Export CSV**. A banner confirms the export.

About the exports:

- The CSV uses the filters you applied.
- The "Teams" column lists up to 20 teams for each repository.
- The GitHub Docs don't list a CSV export for campaigns or the secret scanning report, so copy those numbers into your review by hand.
- The docs also list an export for the "Code scanning on pull requests" report, which this module doesn't use.

**You should see…** three CSV files in your downloads.

When you finish the workshop, delete the downloaded CSV files unless your team keeps them in an approved place.

</details>

## Lab 6: Set targets and a quarterly review

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Metrics only help if someone acts on them. A short quarterly review turns this session's numbers into targets, owners and dates. The targets and this template are workshop content, not a GitHub feature.

1. Copy the template below.
2. Paste it into your team's planning document, or into a new issue in `<your-repo>`.
3. Fill in the coverage rows from Lab 1 or the Coverage CSV.
4. Fill in the open alert rows from Lab 2.
5. Fill in the time to remediate rows from Lab 3.
6. Fill in the bypass rows from Lab 4.
7. Set a target for each row.
8. List any exceptions, with a reason and a review date.
9. Add actions, each with one owner and a due date.
10. Set the next review date.

```markdown
# Security posture review: <your-team>, <quarter>

- Review date: <date>
- Scope: <the filter you used, such as a team or squad>
- Date range (date picker): <range>

## Coverage targets

| Feature | Repositories enabled | Repositories not enabled | Target by next review |
| --- | ---: | ---: | --- |
| Secret scanning alerts | | | |
| Push protection | | | |
| Dependabot alerts | | | |
| Dependabot security updates | | | |
| Code scanning | | | |

## Open critical and high alerts

| Filter | Open alerts | Average age (days) | Target by next review |
| --- | ---: | ---: | --- |
| tool:codeql severity:critical | | | |
| tool:codeql severity:high | | | |
| tool:dependabot severity:critical | | | |
| tool:dependabot severity:high | | | |
| tool:secret-scanning | | | |

## Time to remediate targets

| Filter | Mean time to remediate | Net resolve rate | Target by next review |
| --- | ---: | ---: | --- |
| All alerts | | | |
| severity:critical | | | |
| severity:high | | | |

## Push protection bypass trends

| Metric | This quarter | Last quarter | Trend | Notes |
| --- | ---: | ---: | --- | --- |
| Secrets bypassed | | | | |
| Secrets successfully blocked | | | | |
| Bypass requests denied or expired | | | | |

## Exceptions

| Repository or alert | Reason | Approved by | Review by |
| --- | --- | --- | --- |
| | | | |

## Actions and owners

| Action | Owner | Due |
| --- | --- | --- |
| | | |

## Next review

- Next review date: <date>
```

**You should see…** a filled-in review with a current value, a target and an owner for each row. For example, a team might aim for push protection on every repository, or no critical alert older than 30 days. These are examples, not GitHub recommendations. Agree on your own targets with your teams.

</details>

## Use this module as the day-two readout for M6: Security campaign hack

At the end of M6, use the same views to compare squads.

1. In the sidebar, click **Overview**.
2. In the search box, type the following and press Enter:

   ```text
   props.squad:<squad-name>
   ```

3. Click the **Remediation** tab to show alerts closed and time to remediate.
4. Repeat for each squad.
5. In the sidebar, click **Campaigns** to show campaign progress.

Custom property filters (`props.`) are in public preview and work only on the organization-level Overview. On Risk and Coverage, filter by this instead:

```text
repo:burrow-squad-<squad-name>
```

Secret scanning campaigns are also in public preview.

## Next step

[Choose another module from the catalog](../../README.md#modules)

## References

- [Security overview](https://docs.github.com/en/code-security/concepts/security-at-scale/security-overview)
- [Security overview permissions](https://docs.github.com/en/code-security/reference/permissions/security-overview)
- [Assessing adoption of security features](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/assessing-adoption-code-security)
- [Security configuration statuses](https://docs.github.com/en/code-security/reference/security-at-scale/configuration-statuses)
- [Viewing security insights](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/viewing-security-insights)
- [Security overview dashboard metrics](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-metrics)
- [Assessing the security risk of your code](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/assessing-code-security-risk)
- [Available filters for security overview](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-filters) (repository property filters are in public preview)
- [Viewing metrics for secret scanning push protection](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/viewing-metrics-for-secret-scanning-push-protection) (public preview)
- [Reviewing requests to bypass push protection](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/manage-bypass-requests/review-bypass-requests)
- [Exporting data from security overview](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/export-data)
- [Auditing security alerts](https://docs.github.com/en/code-security/concepts/security-at-scale/audit-security-alerts)
- [Reviewing the audit log for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) (organization owners only)

Last verified: YYYY-MM-DD
