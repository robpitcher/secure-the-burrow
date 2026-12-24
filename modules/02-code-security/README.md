# M2: Code Security

**Outcome:** Turn on CodeQL default setup, triage Burrow's alerts, fix one with Copilot Autofix and block risky merges with a ruleset.

**Duration:** 60 min

**Audience:** Developers, tech leads, AppSec

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Turn on default setup and walk Burrow's findings](#lab-1-turn-on-default-setup-and-walk-burrows-findings) | Turn on CodeQL scanning and read an alert's path from user input to risky code |
| [Lab 2: Triage: fix or dismiss](#lab-2-triage-fix-or-dismiss) | Decide which alerts to fix, and dismiss one with a clear reason |
| [Lab 3: Fix an alert with Copilot Autofix](#lab-3-fix-an-alert-with-copilot-autofix) | Generate a proposed fix, then check that it really closes the alert |
| [Lab 4: Block risky merges with a ruleset](#lab-4-block-risky-merges-with-a-ruleset) | Stop pull requests that add serious alerts from merging |

## Before you start

- Required role and settings:
  - Admin role on `<your-repo>`, your copy of the Burrow template in `<your-org>`.
  - GitHub Actions is enabled on `<your-repo>`.
  - GitHub Code Security is enabled on `<your-repo>` if it's private or internal.
  - Copilot Autofix is on by default; ask your facilitator if an admin turned it off.
- GitHub Skills: [introduction-to-codeql](https://github.com/skills/introduction-to-codeql)

## Lab 1: Turn on default setup and walk Burrow's findings

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Default setup is the quickest way to run CodeQL: GitHub picks the languages and queries, and you don't maintain a workflow file. It scans when you enable it, on each push and pull request to the default branch, and weekly. The alerts you see today are the baseline every later fix is measured against.

1. On GitHub, open `<your-repo>`.
2. Click **Settings**.
3. In the "Security and quality" section of the sidebar, click **Advanced Security**.
4. Under "Code Security", to the right of "CodeQL analysis", select **Set up**.
5. Click **Default**.
6. In the "CodeQL default configuration" dialog, check that Python and C# are listed, and leave both on.
7. Click **Enable CodeQL**.
8. Click the **Actions** tab.
9. Open the CodeQL run that default setup started.
10. Wait for the run to finish. It usually takes a few minutes.
11. Click the **Security and quality** tab.
12. In the left sidebar, click **Code scanning**.
13. In the tools dropdown, click **Manage tools**.
14. Check the percentage of Python files that CodeQL scanned. Python should show a high percentage.
15. In the left sidebar, click **Code scanning** to return to the alert list.
16. Click the "SQL query built from user-controlled sources" alert in `app/burrow/views.py`.
17. Click **Show paths** to follow the search term from the request to the database query. Notice:
    - The source: `request.args` in `search()`, where the search term enters the app.
    - The sink: the `execute()` call, where the term becomes part of the SQL query.
    - Nothing in between makes the term safe, so the alert is real. You'll use this check in Lab 2.
18. In the left sidebar, click **Code scanning** to return to the alert list.
19. In the search box above the alert list, paste this filter after the existing text, then press Enter:

    ```text
    path:app/burrow/views.py
    ```

20. Open each of the other alerts in `app/burrow/views.py` and find the Burrow feature it affects: search suggestions, photos, passport import or the thumbnail tool.
21. In the left sidebar, click **Code scanning**.
22. In the search box above the alert list, replace `path:app/burrow/views.py` with this filter, then press Enter:

    ```text
    path:app/vendor/cheekpouch/__init__.py
    ```

23. Open the "SQL query built from user-controlled sources" alert in `app/vendor/cheekpouch/__init__.py`.
24. Note that it's in `legacy_stash()`, a vendored library that Burrow ships but didn't write.

**You should see…**

- Six open Python alerts.
  - Five are in `app/burrow/views.py`: "SQL query built from user-controlled sources" and "Reflected server-side cross-site scripting" in `search()`, "Uncontrolled data used in path expression" in `photos()`, "Deserialization of user-controlled data" in `import_passport()`, and "Uncontrolled command line" in `add_photo()`.
  - The sixth is "SQL query built from user-controlled sources" in `legacy_stash()` in `app/vendor/cheekpouch/__init__.py`.
- Three C# alerts in `app-csharp/Program.cs`, also found by default setup: "SQL query built from user-controlled sources" in `SearchBurrows()` and `FindBooking()`, and "Cross-site scripting" in `SearchBurrows()`.
  - Leave them open. They're material for the optional [Lab 8 in M5: CodeQL deep dive](../05-codeql-deep-dive/README.md#lab-8-optional-compiled-languages-and-build-modes).

</details>

## Lab 2: Triage: fix or dismiss

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Not every alert needs a code change, but every dismissal is a decision that someone will read later. A dismissed alert is closed in all branches, and the reason you pick may affect whether a query keeps running in future analysis. Your comment stays in the alert timeline as justification for audits and reports.

1. Click the **Security and quality** tab.
2. In the left sidebar, click **Code scanning**.
3. In the search box above the alert list, paste this filter after the existing text, then press Enter:

    ```text
    path:app/burrow/views.py
    ```

4. Click the "Uncontrolled data used in path expression" alert.
5. Click **Show paths**. Notice:
    - The source: the `file` value from the photo link's URL, read by `request.args` in `photos()`.
    - The sink: `send_file()`, which sends back whatever file that path points to.
    - Nothing in between keeps the path inside the photo folder. A request for `../burrow.sqlite` would download Burrow's database.
6. Leave this alert open. User data really reaches a risky call, so the alert needs a fix. You'll fix it with Copilot Autofix in Lab 3.
7. In the left sidebar, click **Code scanning**.
8. Click the "Reflected server-side cross-site scripting" alert.
9. Click **Show paths**. Notice:
    - The source: the search term from the URL, read by `request.args` in `search()`.
    - The sink: the "No burrows match" message that `search()` returns for search suggestions when nothing matches.
    - Nothing in between escapes the term. A search term that contains a script would run in the visitor's browser, so CodeQL is right again.
10. For practice, suppose your team is removing search suggestions in the next release and accepts the risk until then. Click **Dismiss alert**.
11. Choose the "won't fix" reason.
    - Won't fix means the risk is real but accepted, which matches this scenario.
    - Don't choose "false positive". That reason means CodeQL is wrong, and here it isn't.
    - Use "used in tests" only for code that never ships.
12. In the comment, type:

    ```text
    Won't fix: search suggestions are being removed in the next release. Practice dismissal for M2 Lab 2. Reopening it next.
    ```

13. Confirm the dismissal.
14. In the left sidebar, click **Code scanning**.
15. In the search box above the alert list, filter with:

    ```text
    is:closed
    ```

    The dismissed alert appears in the closed list.

16. Open the alert you dismissed.
17. Read the reason and comment in the alert's timeline. Anyone who reviews this alert later sees why it was closed.
18. Reopen the alert, because the scenario was only practice.

**You should see…**

- The "Uncontrolled data used in path expression" alert is still open, ready for Lab 3.
- The "Reflected server-side cross-site scripting" alert is open again, and its timeline shows your won't-fix dismissal and comment.

</details>

## Lab 3: Fix an alert with Copilot Autofix

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Copilot Autofix suggests a code change for a CodeQL alert and can open a pull request for you, so a fix starts in minutes instead of days. It's a proposed fix, not a verdict: it can miss a case, and code scanning on its pull request can still find a problem. You review it like any other change, and you don't merge it until code scanning is clean.

1. Click the **Security and quality** tab.
2. In the left sidebar, click **Code scanning**.
3. Click the "Uncontrolled data used in path expression" alert in `photos()`.
4. At the top of the page, click **Generate fix**.

    > [!NOTE]
    > If you see **Assign to Copilot** instead, your organization has agentic autofix on. Click **Assign to Copilot**, wait a few minutes for Copilot to open a pull request, then go to step 8. Agentic autofix runs CodeQL to check its own fix and says in the pull request description whether the check passed. It uses AI credits and GitHub Actions minutes.

5. Wait for the suggested fix and its explanation to appear.
6. Review the suggestion with this checklist:
    - Root cause: does it keep `file` inside the photo folder for any input, such as `../burrow.sqlite`, rather than blocking one string?
    - Behavior: does a normal photo name still load?
    - Tests: does it add or update a test? If not, note the test you'd add.
7. At the bottom of the page, click **Commit to new branch**.
8. Open the new pull request.
9. Click the **Files changed** tab and read the diff.
10. Click the **Conversation** tab.
11. If the pull request is a draft, click **Ready for review** in the merge box.
12. Wait for the **Code scanning results** check to finish.
13. Review any code scanning annotations on the **Conversation** tab, even if the check passes. Lower-severity alerts can appear as warnings or notes without failing the check.
    - Compare each alert with the original alert in `photos()`. It may describe a different problem.
    - If the pull request adds an alert, don't merge. Use one of these options, then go back to step 12:
        - **Watch and fix:** in the merge box, click **Watch and fix**, then select **Address code scanning alerts**. Copilot pushes a fix to this pull request. This needs a paid Copilot plan with Copilot in the cloud, and it uses AI credits charged to the pull request's author.
        - **Agentic autofix,** if your organization has it on: close this pull request, open the "Uncontrolled data used in path expression" alert again, and click **Assign to Copilot**. Review Copilot's new pull request from step 8.
        - If neither option is available, ask your facilitator.
14. Use the checklist in step 6 to confirm that the latest change keeps `file` inside the photo folder. If it doesn't, ask your facilitator for help before merging.
15. Click **Merge pull request** only when the check passes, the change fixes the original problem and no new alerts remain.
16. Click **Confirm merge**.
17. Wait for default setup to finish scanning the default branch.
18. Open the "Uncontrolled data used in path expression" alert again.

**You should see…** The alert in `photos()` is closed as fixed, and its timeline links to your merged pull request. The other alerts are still open.

</details>

## Lab 4: Block risky merges with a ruleset

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Alerts only help if new ones can't slip into the default branch. A ruleset with code scanning merge protection blocks a pull request when CodeQL finds an alert at or above your thresholds, or when the analysis hasn't finished.

1. Click **Settings**.
2. In the left sidebar, under "Code, planning, and automation", click **Rulesets**.
3. Click **New ruleset**.
4. Click **New branch ruleset**.
5. Under "Ruleset name", type:

   ```text
   burrow-merge-guard
   ```

6. Click **Disabled**, then select **Active**.
7. In the "Target branches" section, select **Add a target**.
8. Choose to include the default branch.
9. Under "Branch protections", select **Require code scanning results**.
10. Under "Required tools and alert thresholds", click **Add tool**.
11. Select "CodeQL".
12. Click **Alerts** and select **Errors**.
13. Click **Security alerts** and select **High or higher**.
14. Click **Create**.
15. Click the **Code** tab.
16. Open `app/burrow/views.py`.
17. Click the pencil icon to edit the file.
18. In `app/burrow/views.py`, go to line 250, where `add_photo()` begins. Below the function, leave two blank lines, then paste this new route:

    ```python
    @bp.route("/host/ping")
    def ping_burrow() -> Response:
        """Check that a host's burrow answers the door."""
        target = request.args.get("target", "")
        result = subprocess.run(f"ping -c 1 {target}", shell=True, capture_output=True, text=True)
        return Response(result.stdout, mimetype="text/plain")
    ```

19. Click **Preview** and check that the new lines keep the same indentation as the code above them.
20. Click **Commit changes...**
21. Choose to create a new branch for this commit and start a pull request.
22. Click **Propose changes**.
23. Click **Create pull request**.
24. Wait for the **Code scanning results** check to finish. It fails with a new "Uncontrolled command line" alert on the `subprocess.run` line in `ping_burrow()`.
25. Read the merge box at the bottom of the **Conversation** tab. It doesn't let you merge.
26. Click **Close pull request**.
27. Click **Delete branch**.

**You should see…**

- The test pull request is closed.
- Its branch is deleted.
- The `burrow-merge-guard` ruleset is still active.

</details>

## Next step

[M3: Supply chain](../03-supply-chain/README.md), or [M5: CodeQL deep dive](../05-codeql-deep-dive/README.md) for the deep dive.

## References

- [Configuring default setup for code scanning](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning)
- [About setup types for code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types)
- [Use the tool status page for code scanning](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/use-the-tools-status-page-for-code-scanning)
- [Assessing code scanning alerts for your repository](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts)
- [Code scanning alerts](https://docs.github.com/en/code-security/concepts/code-scanning/code-scanning-alerts)
- [Python queries for CodeQL analysis](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-queries/python-built-in-queries)
- [Resolving code scanning alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts)
- [About autofix for code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning)
- [Reviewing agentic autofix pull requests](https://docs.github.com/en/code-security/tutorials/manage-security-alerts/reviewing-agentic-autofix-pull-requests)
- [Getting pull requests ready to merge with Agent Merge](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/watch-and-fix-pull-requests)
- [Changing the stage of a pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request)
- [Merging a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request)
- [Code scanning merge protection](https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection)
- [Set code scanning merge protection](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/set-merge-protection)
- [Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)
- [Editing files](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)
- [Triaging code scanning alerts in pull requests](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/triage-alerts-in-pull-requests)
- [Closing a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/closing-a-pull-request)
- [Deleting and restoring branches in a pull request](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/deleting-and-restoring-branches-in-a-pull-request)

Last verified: 2026-12-22
