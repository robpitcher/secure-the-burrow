# M2: Code Security: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

Timing is for a 60-minute session.

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction | 5 | Every learner is an admin on `<your-repo>`, Actions is enabled, and the **Security and quality** tab opens. |
| Lab 1: Default setup | 15 | Default setup is on, the first run finished, and six Python alerts are open. |
| Lab 2: Triage | 10 | The practice dismissal shows in the timeline, and the alert is open again. |
| Lab 3: Copilot Autofix | 15 | The Autofix pull request is merged and the `photos()` alert is closed as fixed. |
| Lab 4: Merge protection | 10 | The test pull request was blocked, then closed with its branch deleted, and `burrow-merge-guard` is still active. |
| Debrief | 5 | Learners can explain find, decide, fix and prevent with their own alerts. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Every alert is a path from a source (user input) to a sink (a risky call). **Show paths** is the fastest way to explain an alert to a developer.
- Default setup needs no workflow file.
  - GitHub picks the languages and the default query suite, then scans on push, on pull requests to the default branch and weekly.
  - It analyzes C# in `app-csharp/` with build mode none; the optional build-mode lab in M5: CodeQL deep dive picks that up.
- The tool status page answers "did CodeQL actually look at my code?" Check the percentage of Python files scanned before trusting a clean result.
- The `legacy_stash()` alert sits in vendored code.
  - Burrow ships it but didn't write it, so the fix belongs upstream.
  - Ask learners to leave it open: M5: CodeQL deep dive excludes `vendor/` and gets the finding back with a model pack.
- Dismissing is a decision, not a cleanup.
  - A dismissal closes the alert in all branches.
  - The reason may affect whether a query keeps running in future analysis.
  - The comment is the audit trail.
- Copilot Autofix needs no Copilot license and uses no AI credits.
  - It works on alerts on the default branch.
  - It's best effort, and it opens a draft pull request.
  - Review it like a colleague's code.
  - Code scanning runs on the fix's pull request too. If it finds an alert, **Watch and fix** (Agent Merge) or agentic autofix can iterate on the fix, and a learner still reviews the result.
- Merge protection isn't a status check.
  - It blocks a pull request when a required tool finds an alert at or above the thresholds, when the analysis is still running, or when the tool isn't set up.
  - All lines of the alert must be in the pull request's diff, so old alerts don't block new work.
- Severity and security severity are different.
  - The **Alerts** threshold uses error, warning and note.
  - The **Security alerts** threshold uses CVSS: critical is 9.0 or above, high is 7.0 to 8.9.
- The arc: find (Lab 1), decide (Lab 2), fix (Lab 3), prevent (Lab 4).

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Default setup with the default query suite should raise these alerts.
- Rule IDs are from the CodeQL Python and C# queries.
- Six Python alerts appear: five in `app/burrow/views.py` and one in `app/vendor/cheekpouch/__init__.py`.
- Three C# alerts appear in `app-csharp/Program.cs`.
- Confirm the list during the dry run, because alert counts can shift between CodeQL releases.

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | `py/sql-injection` in `search()`: the burrow search builds its `LIKE` query from `q` with an f-string. | Search for `x' OR 1=1 --`. Every burrow appears. |
| 1 | `py/reflective-xss` in `search()`: the search suggestions (`partial=1`) echo `q` without escaping when nothing matches. | Open `/search?partial=1&q=<img src=x onerror=alert(1)>`. The alert box runs. |
| 1 | `py/path-injection` in `photos()`: `file` is joined to the photo folder and sent with `send_file`. | Open `/photos?file=../burrow.sqlite`. The database downloads. |
| 1 | `py/unsafe-deserialization` in `import_passport()`: passport files are read with `yaml.load(..., Loader=yaml.Loader)`. | A passport file with a `!!python/object` tag creates a Python object during import. |
| 1 | `py/command-line-injection` in `add_photo()`: the thumbnail size from the host form goes into a `shell=True` command. | Change the size option's value in the browser's developer tools to `160 & echo hi > hi.txt`, then add a photo. A new `app/hi.txt` file appears. |
| 1 | `py/sql-injection` also appears in `legacy_stash()` in `app/vendor/cheekpouch/__init__.py`, because default setup analyzes `app/vendor/`.<br>It's a true positive in vendored code: the fix belongs upstream, and `cheekpouch.lookup()` is the safe replacement.<br>M5: CodeQL deep dive excludes `vendor/` and brings this finding back with a model pack. | Check the alert's file path.<br>Look up any stay with code `X' OR '1'='1`. |
| 1 | The SeedPay key is a secret scanning finding, not a CodeQL alert. | See the [M1: Secret Protection answer key](../01-secret-protection/facilitator.md#answer-key). |
| 1 | Three C# alerts in `app-csharp/Program.cs`, all high: `cs/sql-injection` in `SearchBurrows()` and `FindBooking()`, and `cs/web/xss` in `SearchBurrows()`.<br>Leave C# on.<br>These alerts are material for the optional Lab 8 (build modes) in M5: CodeQL deep dive. | Check that each alert's file path is `app-csharp/Program.cs`.<br>See row 8 of the [M5: CodeQL deep dive answer key](../05-codeql-deep-dive/facilitator.md#answer-key). |
| 1 | The tool status page lists Python with a high percentage of files scanned and shows the default setup configuration. | **Security and quality** > **Code scanning**, then **Manage tools** in the tools dropdown. |
| 2 | The "Uncontrolled data used in path expression" alert in `photos()` is a true positive, so the decision is fix.<br>Learners leave it open for Lab 3.<br>All five `views.py` alerts are true positives; the sources are `request.args` in `search()` and `photos()`, `request.files` in `import_passport()`, and `request.form` (`size`) in `add_photo()`. | Use the proof-of-concept checks in the Lab 1 rows. |
| 2 | The practice dismissal of the "Reflected server-side cross-site scripting" alert shows "won't fix" and the comment `Won't fix: search suggestions are being removed in the next release. Practice dismissal for M2 Lab 2. Reopening it next.` in the timeline.<br>Then the alert is open again. | Filter with `is:closed` before reopening.<br>Check the open list after. |
| 2 | Discussion:<br>False positive means CodeQL is wrong.<br>Used in tests means the code never ships.<br>Won't fix means the risk is accepted.<br>A vague comment is a finding in its own right. | Ask two learners to read their dismissal comment aloud. |
| 3 | The Copilot Autofix fix for `py/path-injection` in `photos()` keeps `file` inside `PHOTO_DIR`, for example with `send_from_directory`, `safe_join`, or a normalized path checked against the photo folder. | After merging, `/photos?file=../burrow.sqlite` returns "No such burrow photo." or another 404 instead of the database.<br>Gallery photos on a burrow page still load. |
| 3 | After the default-branch scan, the `photos()` alert is closed as fixed and links to the merged pull request.<br>The other five Python alerts are still open. | Open the alert and read its timeline. |
| 3 | Step 6 tests question: in the dry run, Copilot Autofix didn't add a test.<br>A good answer adds a regression test that asks for `../burrow.sqlite` and expects a 404, next to the existing photo checks in `test_photos_and_older_database()` in `app/tests/test_burrow.py`.<br>See the sample test below the table. | The sample test fails before the fix (Burrow returns the database with a 200) and passes after it. |
| 3 | In the dry run, code scanning reported an alert on the first Autofix pull request. A new alert can describe a different problem from the original one.<br>Lower-severity alerts can appear as warnings or notes even when **Code scanning results** passes. | Before merging, review the annotations in **Conversation** and the latest diff in **Files changed**. The check passes, `photos()` keeps files inside the photo folder and no new alerts remain. |
| 3 | Alternative target: the `py/sql-injection` fix in `search()` passes the search term as a parameter, for example `LIKE ?` with `f"%{term}%"` as the value.<br>Don't use the `legacy_stash()` alert, because M5: CodeQL deep dive needs it. | Search for `x' OR 1=1 --`. No burrows appear. |
| 4 | Ruleset `burrow-merge-guard`:<br>**Active**.<br>Targets the default branch.<br>**Require code scanning results** with tool "CodeQL".<br>**Alerts** set to **Errors** and **Security alerts** set to **High or higher**. | **Settings** > **Rulesets**. |
| 4 | The test pull request adds `ping_burrow()` and raises `py/command-line-injection` ("Uncontrolled command line", severity error, security severity 9.8, critical) on the `subprocess.run` line.<br>The **Code scanning results** check fails.<br>The merge box blocks the merge. | Open the check's annotation in the **Files changed** tab. |
| 4 | The existing `add_photo()` alert doesn't block the test pull request, because its lines aren't in the diff. | Only one new alert shows on the pull request. |
| 4 | Cleanup:<br>The test pull request is closed.<br>Its branch is deleted.<br>The ruleset is still **Active**. | The **Closed** filter in the pull request list shows the test pull request.<br>**Settings** > **Rulesets** shows `burrow-merge-guard` as active. |

- A local check with CodeQL 2.27.7, the default code-scanning suite and the repository root as source root found exactly the six Python Lab 1 alerts: `app/burrow/views.py` lines 38, 46, 86, 200 and 272, and `app/vendor/cheekpouch/__init__.py` line 20.
- The security-extended suite adds nothing for Burrow's Python code.
- Line numbers shift after Lab 3 merges.

Sample answer for the Lab 3 step 6 tests question, added to the `BurrowTests` class in `app/tests/test_burrow.py`:

```python
def test_photos_stay_in_photo_folder(self) -> None:
    """A photo name can't reach files outside the photo folder."""
    response = self.client.get("/photos?file=../burrow.sqlite")
    self.assertEqual(response.status_code, 404)
```

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| No **Set up** button next to "CodeQL analysis". | GitHub Actions is disabled, or GitHub Code Security isn't enabled on a private or internal copy. | Enable Actions in **Settings**, and ask an org owner to enable Code Security for `<your-repo>`. |
| The "CodeQL default configuration" dialog doesn't list the languages. | The dialog shows a summary. | Click **Edit** to see the "Languages" section. Confirm in the dry run. |
| Learners can't find the default setup run in the **Actions** tab. | The docs don't name the run. | In the dry run, note the run name shown for default setup and tell learners. |
| The first analysis takes a long time. | Runner queues, and default setup analyzes C# as well as Python. | Time the first run in the dry run. Start the talk track on source and sink while it runs. |
| Learners ask whether to turn off C#. | Default setup found `app-csharp/`. | Leave C# on. Its alerts are material for the optional Lab 8 (build modes) in M5: CodeQL deep dive. |
| No `legacy_stash()` alert in Lab 1. | `app/vendor/__init__.py` is missing in `<your-repo>`, so CodeQL doesn't link `cheekpouch` to Burrow's code. | Check that `<your-repo>` was created from the current template. Tell the facilitator team, because M5: CodeQL deep dive depends on this alert. |
| The `legacy_stash()` alert shows a **Library** label. | GitHub labels alerts in library or third-party code by file path. | The alert is still real. Use it to explain why M5: CodeQL deep dive excludes `app/vendor/`. Note in the dry run whether the label appears. |
| Dismiss reason labels or the confirm button look different. | The docs list the reasons (false positive, won't fix, used in tests) but don't print the UI labels. | Confirm the labels and the confirm button in the dry run. |
| Learners can't find the reopen button. | The docs say to reopen the alert but don't print the button label. | Confirm the label in the dry run. |
| The dismissed alert isn't in the list. | The list shows open alerts by default. | Filter with `is:closed`. |
| No **Generate fix** button. | Agentic autofix is on (the button is **Assign to Copilot**), an admin turned off Copilot Autofix, or Autofix can't suggest a fix. | If **Assign to Copilot** shows, learners follow the note in Lab 3 step 4. Otherwise ask an admin to turn Autofix back on, or use the `search()` SQL injection alert. |
| The Autofix pull request has a code scanning annotation. | The change may leave the original problem unresolved or introduce a different one. | Compare the rule and location with the original alert. Follow Lab 3 step 13 to address the finding, then review the updated diff. For the `photos()` issue, a manual fix can use `send_from_directory`. |
| No **Watch and fix** button in the merge box. | The learner has no paid Copilot plan with Copilot in the cloud, or the repository's **Enable automations** Copilot policy is off. | Use agentic autofix if it's on, or fix the pull request by hand with `send_from_directory`. |
| A learner runs Autofix on the `legacy_stash()` alert. | It's also titled "SQL query built from user-controlled sources". | Close that pull request without merging and use the `photos()` or `search()` alert. M5: CodeQL deep dive needs the vendor alert open. |
| The Autofix pull request can't be merged yet. | Autofix opens a draft pull request. | Click **Ready for review** in the merge box. |
| The alert is still open after the merge. | The default-branch scan hasn't finished. | Wait for the run in the **Actions** tab, then reload the alert. |
| The alert stays open after the scan. | The fix uses a check CodeQL doesn't recognize, or the fix doesn't cover every input. | Review the diff together. A weak suggestion is the lesson: fix it by hand with `send_from_directory`. |
| No option to include the default branch under "Target branches". | The docs say to select how to include targets but don't print the option label. | Confirm the label in the dry run. |
| The test pull request merges. | The ruleset is **Disabled**, targets the wrong branch, or the learner is on the bypass list. | Open the ruleset, set it to **Active**, check the target, and remove bypass entries. |
| No new alert on the test pull request. | The pasted code broke Python indentation, so CodeQL couldn't parse the file. | Check the **Files changed** tab. Fix the indentation with a new commit on the same branch. |
| The merge box blocks before any results show. | Merge protection waits for the analysis in progress. | Wait for **Code scanning results** to finish. |
| Copilot Autofix suggests a fix on the test pull request. | Autofix can comment on new alerts in pull requests. | Don't commit it. Close the pull request as written in Lab 4. |
| The web editor won't commit to the default branch. | The ruleset protects it, and the web editor proposes a new branch. | Expected. Commit to a new branch and open a pull request. |
| The new-branch option in **Commit changes...** looks different. | The docs describe the choice but don't print its label. | Confirm the label in the dry run. |
| A later module can't commit to the default branch. | `burrow-merge-guard` blocks the change. | Open the ruleset, click **Active**, select **Disabled**, and save. Confirm the save button label in the dry run. |
| M5: CodeQL deep dive shows one fewer Python alert than its answer key. | Lab 3 fixed the `photos()` alert on the default branch. | Expected. Subtract the fixed `photos()` alert when you compare counts. |
| Merge protection doesn't stop a direct push. | The docs describe merge protection for pull requests only. | Confirm the behavior in the dry run. Teach it as a pull request control. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Turn on default setup in `<your-repo>` before the session, so the first run is done. Show the tool status page and the six Python alerts live.
- Run **Generate fix** on the `photos()` alert ahead of time and keep the draft pull request open. Show the review checklist live, then merge.
- Create `burrow-merge-guard` and the test pull request ahead of time. Show the failed **Code scanning results** check and the blocked merge box live, then close the pull request and delete its branch.

### Optional: agentic autofix demo

Run this only after Lab 3, and only on an organization-owned repository. Agentic autofix isn't available for repositories owned by Enterprise Managed Users.

- Cost: each agent session consumes Code Security AI credits and GitHub Actions minutes.
- Who: an enterprise owner or security manager allows it, then an organization owner or security manager turns it on.
- Scope: the setting changes `<your-org>`. While it's on, **Assign to Copilot** replaces **Generate fix** for learners. Lab 3 step 4 covers that path, but finish Lab 3 first if you want every learner to see **Generate fix**.
- Organizations that used the preview must turn it on again.

Steps:

1. If your enterprise doesn't allow agentic autofix yet, open **Policies** > **Advanced Security** in the enterprise, and for the **Agentic Autofix** policy select **All organizations: Allowed**.
2. In `<your-org>`, open **Settings**, and in the "Security and quality" section click **Advanced Security**, then **Global settings**.
3. Under "Code scanning", set **Agentic Autofix** to **On**.
4. In `<your-repo>`, open an open alert other than the `legacy_stash()` alert, for example "Deserialization of user-controlled data".
5. Under "Assignees", click **Assign to Copilot**.
6. Wait a few minutes for Copilot to open a pull request.
7. Review the pull request. Point out where Copilot says whether it validated the fix or thinks the alert is a false positive.
8. Close the pull request without merging.

Reversal:

1. In `<your-org>` **Global settings**, set **Agentic Autofix** to **Off**.
2. If you changed the enterprise policy for the demo, set it back to **All organizations: Not allowed**.
3. Open an alert in `<your-repo>` and check that **Generate fix** is back.

See [Managing access to agentic autofix for code scanning](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/managing-access-to-agentic-autofix-for-code-scanning) and [Reviewing agentic autofix pull requests](https://docs.github.com/en/code-security/tutorials/manage-security-alerts/reviewing-agentic-autofix-pull-requests).

</details>
