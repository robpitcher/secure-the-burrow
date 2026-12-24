# M6: Security campaign hack

> [!WARNING]
> 🚧 This module hasn't had its first dry run yet. Some steps or GitHub UI labels may not match. If something differs, open an issue in this repository.

**Outcome:** Coordinate a squad response to a security campaign.

**Duration:** --

**Audience:** Developer squads and AppSec champions

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Pick your targets](#lab-1-pick-your-targets) | Review all of your squad's alerts and decide what to fix first |
| [Lab 2: Join your campaign](#lab-2-join-your-campaign) | Give every campaign alert an owner |
| [Lab 3: Fix code alerts with Copilot Autofix](#lab-3-fix-code-alerts-with-copilot-autofix) | Fix, review and merge code changes, or record why you dismissed an alert |
| [Lab 4: Clean up secrets](#lab-4-clean-up-secrets) | Move secrets out of the code and close their alerts with a record |
| [Lab 5: Ship grouped Dependabot updates](#lab-5-ship-grouped-dependabot-updates) | Clear many Dependabot alerts with one pull request |
| [Lab 6: Present your day-two readout](#lab-6-present-your-day-two-readout) | Report what you closed, what's left and what to run next |

## The challenge

Burrow launches next week. Thousands of hamsters will search for burrows, upload photos and pay in seeds. Your squad's job is to make Burrow safe for hamsters before launch day.

Each squad has its own copy of Burrow, with every alert the template ships with. Your facilitator runs a security campaign for your squad's code scanning alerts and a shared campaign for leaked secrets. You fix what you can, make a written decision on the rest, and close the hack with a short readout.

Points come from the rubric below. Your facilitator tallies them by hand at each checkpoint.

## Before you start

- Squad repository: `<your-org>/burrow-squad-<squad-name>`.
  - Your facilitator creates it and gives your squad team the admin role on it.
  - The admin role lets your squad see and close secret scanning alerts, because write access shows only code scanning and Dependabot alerts.
- Squad name: the value your facilitator set in the `squad` repository property. You use it in security overview filters.
- Campaign links: your facilitator shares them at kickoff.
- Squad roles: four or five developers, plus one AppSec champion who checks dismissals and keeps the squad's decision log.
- A codespace or local clone of your squad repository, with Python 3.12. Run Burrow with:

  ```bash
  python app/dev.py
  ```

- Optional: a GitHub Copilot license for Copilot Chat. Copilot Autofix doesn't need one.
- Background: [M1: Secret Protection](../01-secret-protection/README.md), [M2: Code Security](../02-code-security/README.md) and [M3: Supply chain](../03-supply-chain/README.md) cover the single-repository versions of these skills.

## Triage policy

Every alert your squad touches ends in one of three ways:

| Decision | When to use it | How to record it |
| --- | --- | --- |
| Fix | User data really reaches the risky code, the secret is real, or a safe upgrade exists. | Merge a reviewed pull request. The alert closes as fixed.<br>After you remove a secret from the code, close its alert with the reason its rubric row names. |
| Dismiss with a reason | The alert is a false positive, or the code only runs in tests. | Dismiss the alert, choose the matching reason and write a comment that explains why. |
| Accept risk | The risk is real, but you can't fix it before launch. | Dismiss the alert as won't fix.<br>In the comment, say why, who owns it and when to revisit it.<br>List it in your readout. |

There are no silent dismissals. A dismissal or closure without a comment scores zero.

## Points rubric

| Alert class | Target | Points per fix |
| --- | --- | ---: |
| Code scanning | Critical alert in `app/` | 15 |
| Code scanning | High alert in `app/` | 10 |
| Code scanning | Medium alert in `app/` | 5 |
| Code scanning | Low alert in `app/` | 2 |
| Secret scanning | SeedPay key removed from code, read from an environment variable, and its alert closed as revoked | 10 |
| Secret scanning | Each Burrow pantry token alert (the `BURROW_` custom pattern) closed as used in tests after you remove the token from the code. Only if your facilitator published the custom pattern. | 5 |
| Dependabot | Each package with no open alerts left, scored by its highest alert severity: critical | 15 |
| Dependabot | Each package with no open alerts left, scored by its highest alert severity: high | 10 |
| Dependabot | Each package with no open alerts left, scored by its highest alert severity: medium or low | 5 |
| Dependabot | Bonus: one grouped security update pull request merged | +5 |
| C# (optional) | Bonus: each code scanning alert in `app-csharp/` fixed. C# alerts score only this bonus, not a severity row. | +5 |

Rules:

- Points count only for alerts in your squad repository.
- A fix scores when the alert shows as closed on the default branch.
  - Code scanning and Dependabot alerts must be closed as fixed.
  - Secret scanning alerts must be closed with the reason in their rubric row.
  - A Dependabot package scores only when all of its alerts are closed as fixed.
- A dismissed alert never scores as a fix. It can score only under the dismissal rules below.
- A dismissal or accepted risk with a reason and comment the facilitator accepts scores half points.
- A dismissal or closure without a comment scores 0.
- Each time an alert reopens, it costs 5 points, even if you close it again before the next checkpoint. Record the alert link and the time it reopened in your squad's decision log.
- Each new alert that a squad pull request adds costs 5 points.
- A fix merged without a review from another squad member scores 0.
- The facilitator's tally at each checkpoint is final.

The C# alerts in `app-csharp/` are optional bonus targets. Try them after your Python alerts. [M5: CodeQL deep dive](../05-codeql-deep-dive/README.md) explains how CodeQL analyzes that code.

## Lab 1: Pick your targets

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A squad that sees every alert before it starts fixing can split the work and fix the worst problems first. Security overview shows all of your squad repository's alerts in one place.

1. On GitHub, go to the main page of `<your-org>`.
2. Under the organization name, click the **Security and quality** tab.
3. In the overview's filter bar, filter with:

   ```text
   props.squad:<squad-name>
   ```

   Repository property filters are in public preview.
4. Read the open alert counts on the **Detection** tab.
5. In the left sidebar, click **Code scanning**.
6. Filter with:

   ```text
   is:open repo:burrow-squad-<squad-name>
   ```

7. Note the critical and high alerts. The list has a handful of Python alerts in `app/burrow/` and one in the vendored `app/vendor/cheekpouch/` package, plus any C# alerts.
8. In the left sidebar, click **Secret scanning**.
9. Filter with:

   ```text
   is:open repo:burrow-squad-<squad-name>
   ```

   The list shows at least one open alert.
10. In the left sidebar, click **Dependabot**.
11. Filter with:

    ```text
    is:open repo:burrow-squad-<squad-name>
    ```

    The list shows dozens of alerts across a few Python packages.
12. As a squad, list your targets in priority order, with the points each one is worth.

**You should see…**

- The overview shows open alerts for your squad repository only.
- Your squad has a written target list.

</details>

## Lab 2: Join your campaign

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A campaign gives every alert an owner and a due date, so nothing falls between squad members. It also shows progress to the whole hack in one place.

1. Go to your squad repository.
2. Click the **Security and quality** tab.
3. In the left sidebar, under "Campaigns", click your squad's code campaign.
4. Read the campaign description, the due date and the campaign managers.
5. Click the first alert name in the campaign list.
6. Under "Assignees", assign the squad member who will own the alert.
7. Go back to the campaign view.
8. Repeat steps 5 to 7 until every alert has an owner.
9. In the left sidebar, under "Campaigns", click the secrets campaign. It lists the leaked key in your repository. Secret scanning campaigns are in public preview.
10. Agree who owns the secret clean-up in Lab 4.

**You should see…** Your squad's code campaign lists your squad repository's open code scanning alerts, and each alert shows an assignee.

</details>

## Lab 3: Fix code alerts with Copilot Autofix

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Copilot Autofix suggests a code change for a CodeQL alert and opens a pull request for it, so a fix starts in minutes. The suggestion still needs a human review and a working app before it reaches the default branch.

Each alert owner follows these steps for their alert. If the alert already shows a suggested fix, skip steps 2 and 3.

1. In the campaign view, click the alert name.
2. At the top of the page, click **Generate fix**.
3. Wait for the suggested fix and its explanation to appear.
4. At the bottom of the page, click **Create PR with fix**.
5. Open the new draft pull request.
6. Click the **Files changed** tab and read the diff.
7. In your codespace, switch to the pull request's branch.
8. Open Copilot Chat.
9. Ask: "What does this change fix, and could it break any Burrow route?"
10. Run:

    ```bash
    python app/dev.py
    ```

11. Open the route the alert names and check that a normal request still works.
12. In the pull request, click the **Conversation** tab.
13. In the merge box, click **Ready for review**.
14. Ask a squad member to review the pull request.
15. Wait for the approval and the **Code scanning results** check.
16. Click **Merge pull request**.
17. Click **Confirm merge**.
18. Wait for default setup to finish scanning the default branch.
19. Open the alert again. It's closed as fixed, and its timeline links to your merged pull request.

If Autofix can't suggest a fix, use Copilot Chat to draft one on a new branch. For the alert in vendored code, check whether the vendored package already offers a safe function before you patch it.

To dismiss an alert or accept a risk instead:

1. Open the alert.
2. Click **Dismiss alert**.
3. Choose the reason that matches the triage policy.
4. In the comment, write why, and for an accepted risk, who owns it and when to revisit it.
5. Confirm the dismissal.
6. Add the alert to your squad's decision log.

**You should see…**

- Each fixed alert is closed as fixed.
- Each dismissed alert shows its reason and comment.
- The campaign progress bar moves toward done.

</details>

## Lab 4: Clean up secrets

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Removing a secret from the latest commit doesn't remove it from the history, so anyone with read access can still find it. You rotate the secret, read it from the environment and close the alert with a record of what you did.

1. In your codespace, open `app/config/__init__.py`.
2. Add this line at the top of the file:

   ```python
   import os
   ```

3. Change `SEEDPAY_API_KEY` to read from the environment:

   ```python
   os.environ.get("SEEDPAY_API_KEY", "")
   ```

4. Search the repository for:

   ```text
   BURROW_
   ```

5. Change `PANTRY_API_TOKEN` in `app/config/__init__.py` to read from the environment the same way.
6. Remove the made-up token from every other file the search finds.
7. Run:

   ```bash
   python app/dev.py
   ```

8. Book a burrow at checkout to check that payment still works. Checkout works, using a test key.
9. Open a pull request with your changes.
10. Ask a squad member to review it.
11. Merge the pull request.
12. Click the **Security and quality** tab.
13. In the left sidebar, click **Secret scanning**.
14. Click the **GitHub Personal Access Token** alert. Its validity is `inactive`, because the token behind it was already deleted. In a real leak, you'd revoke the secret with its provider first.
15. Click the "Close as" dropdown menu.
16. Click "Revoked".
17. In the comment, write that the key was already revoked and the code now reads it from an environment variable.
18. Click **Close alert**.
19. If your facilitator published the `BURROW_` custom pattern, close each Burrow pantry token alert the same way, but choose "Used in tests" and write that the token is made up and removed from the code.

**You should see…**

- The search for `BURROW_` finds no tokens.
- The SeedPay alert is in the closed list with the revoked reason and your comment. Secret scanning alerts don't close on their own when you remove the secret, so closing it is your record that the key is revoked and out of the code.
- Checkout still works, using a test key.

</details>

## Lab 5: Ship grouped Dependabot updates

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Four outdated packages bring dozens of Dependabot alerts. One grouped pull request clears them in a single review instead of four separate ones. There are no Dependabot campaigns, so your facilitator tracks this work separately.

1. In your codespace, create the file `.github/dependabot.yml`. If it already exists, add the `groups` block to its `pip` entry instead.
2. Add this content:

   ```yaml
   version: 2
   updates:
     - package-ecosystem: "pip"
       directory: "/app"
       schedule:
         interval: "weekly"
       open-pull-requests-limit: 0
       groups:
         burrow-security:
           applies-to: security-updates
           patterns:
             - "*"
   ```

3. Open a pull request with the file.
4. Ask a squad member to review it.
5. Merge the pull request.
6. Click the **Pull requests** tab.
7. Wait for Dependabot to open one grouped security update pull request. It updates several packages together. Older single-package pull requests may close.
8. Open the Dependabot pull request.
9. Click the **Files changed** tab and read the version changes in `app/requirements.txt`.
10. In your codespace, switch to the Dependabot pull request's branch.
11. Run:

    ```bash
    python app/dev.py
    ```

12. Search for a burrow.
13. Open a burrow page to check that the app still works.
14. If the app doesn't start, ask Copilot Chat to explain the error.
15. If you changed any code, push the fix to the same branch.
16. Ask a squad member to review the pull request.
17. Merge the pull request.
18. Click the **Security and quality** tab.
19. In the left sidebar, click **Dependabot**. The alerts for the updated packages are closed.

The `open-pull-requests-limit: 0` line turns off version updates, so Dependabot only opens security updates.

**You should see…**

- One merged Dependabot pull request that updates several packages together.
- The alerts for the updated packages are closed.
- Burrow still runs.

</details>

## Lab 6: Present your day-two readout

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A campaign ends with a report: what you closed, how fast, what's left and what to run next. That report is how AppSec and leadership decide the next campaign. [M7: Security posture review](../07-security-posture-review/README.md) uses the same views for an organization-wide review.

1. On GitHub, go to the main page of `<your-org>`.
2. Click the **Security and quality** tab.
3. Filter with:

   ```text
   props.squad:<squad-name>
   ```

4. Click the **Remediation** tab.
5. Note the closed alerts and the mean time to remediate. Mean time to remediate is an average over the closed alerts in the filter and date range, so a few slow fixes can raise it.
6. Click the **Detection** tab.
7. Note the open alerts that are left.
8. In the left sidebar, click **Campaigns**.
9. Open your squad's code campaign.
10. Note the campaign progress.
11. Copy the readout template below into your squad's notes.
12. Fill in each row.
13. Present the readout in five minutes or less.

Readout template:

```markdown
# Day-two readout: <squad-name>

| Item | Our numbers |
| --- | --- |
| Alerts closed, by class (code scanning, secret scanning, Dependabot) | |
| Alerts fixed versus dismissed or accepted | |
| Time to fix (mean time to remediate, Remediation tab) | |
| What's left (open alerts, Detection tab) | |
| Accepted risks, with owner and revisit date | |
| C# bonus alerts fixed | |
| Points claimed | |

## What worked

## What slowed us down

## The next campaign we'd run

Name, alert filter, scope and a due date.
```

**You should see…** A filled-in readout with numbers from security overview.

</details>

## Next step

[M7: Security posture review](../07-security-posture-review/README.md)

## References

- [About security campaigns](https://docs.github.com/en/code-security/concepts/security-at-scale/about-security-campaigns)
- [Creating and managing security campaigns](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/remediate-alerts-at-scale/creating-managing-security-campaigns) (secret scanning campaigns are in public preview)
- [Fixing alerts in a security campaign](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/remediate-alerts-at-scale/fixing-alerts-in-security-campaign)
- [Tracking security campaigns](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/remediate-alerts-at-scale/tracking-security-campaigns)
- [Resolving code scanning alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts)
- [Resolving alerts from secret scanning](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts)
- [Defining custom patterns for secret scanning](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/customize-leak-detection/define-custom-patterns)
- [Managing custom properties for repositories in your organization](https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization)
- [Creating a custom security configuration](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/create-custom-configuration)
- [Applying a custom security configuration](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/apply-custom-configuration)
- [Security overview permissions](https://docs.github.com/en/code-security/reference/permissions/security-overview)
- [Configuring Dependabot security updates](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates)
- [Viewing security insights](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/viewing-security-insights)
- [Filters for security overview](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-filters) (repository property filters are in public preview)
- [Security overview dashboard metrics](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-metrics)
- [Auditing security alerts: security alert timelines](https://docs.github.com/en/code-security/concepts/security-at-scale/audit-security-alerts#security-alert-timelines)

Last verified: YYYY-MM-DD
