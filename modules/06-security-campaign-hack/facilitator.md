# M6: Security campaign hack: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

**Duration:** -- (not confirmed until the first dry run). The hack is planned over two days, and the segment minutes below are estimates, not counting lunch and breaks. Finish the [Setup](#setup) at least one working day before day one, so default setup has scanned every squad repository and Dependabot has raised its alerts.

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Day 1: Kickoff and challenge brief | 30 | Every squad can open its repository and both of its campaigns. |
| Day 1: Lab 1, Pick your targets | 30 | Each squad has a written target list in priority order. |
| Day 1: Lab 2, Join your campaign | 20 | Every alert in each code campaign has an assignee. |
| Day 1: Lab 3, Fix code alerts (sprint 1) | 120 | Each squad has merged the `burrow-tests` workflow and at least one reviewed Autofix pull request. |
| Day 1: Checkpoint 1 tally | 20 | Scores are posted. |
| Day 1: Lab 4, Clean up secrets | 60 | The SeedPay alert is closed as revoked, and no `BURROW_` tokens are left in the code. |
| Day 1: Lab 3, Fix code alerts (sprint 2) | 60 | Both critical alerts are fixed, or dismissed with an accepted reason. |
| Day 1: Wrap-up and checkpoint 2 tally | 20 | Scores are posted, and each squad names one blocker for day two. |
| Day 2: Stand-up | 15 | Each squad names its day-two targets. |
| Day 2: Lab 5, Ship grouped Dependabot updates | 90 | The grouped pull request is merged, and its `burrow-tests` check passed. |
| Day 2: Checkpoint 3 tally | 15 | Scores are posted. |
| Day 2: Optional agentic autofix demo | 15 | Learners have seen **Assign to Copilot** open a pull request.<br>If you skip the demo, add the time to the sprint. |
| Day 2: Remediation sprint (any class) | 105 | Code freeze at the end of the segment. |
| Day 2: Lab 6, Present your day-two readout (prepare) | 45 | Every row of each readout is filled in. |
| Day 2: Readouts | 45 | Each squad presents in five minutes or less.<br>For more than seven squads, take time from the sprint. |
| Day 2: Final tally and wrap-up | 30 | Final scores are posted, and the room names the next campaign. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- The story: Burrow launches next week, and every squad owns one copy of it.
  - The goal isn't zero alerts. It's a defensible decision on every alert, with the worst ones fixed.
- A campaign puts an owner and a due date on a set of alerts, and shows progress to everyone.
  - Code scanning campaigns are generally available.
  - Secret scanning campaigns are in public preview.
  - There are no Dependabot campaigns, so Lab 5 is tracked outside the campaigns.
- Campaign managers must be organization owners or security managers. That's why the facilitator creates and manages the campaigns, and squads assign alert owners.
- The triage policy rewards decisions, not volume.
  - A fix scores full points, a dismissal with a good reason scores half, and a silent dismissal scores nothing.
  - The comment is the audit trail.
- Copilot Autofix needs no Copilot license and uses no AI credits.
  - It's a starting point.
  - Review the diff, wait for the tests and code scanning, and get a squad member's review before you merge.
- Removing a secret from the latest commit doesn't remove it from the history.
  - Rotation is the fix, and closing the alert as revoked is the record.
  - The SeedPay slot holds a dummy token that GitHub publishes for practice, so there's nothing to revoke. Squads close the alert as if they had revoked a real key.
- The `BURROW_` tokens are made up, so no built-in pattern finds them.
  - Only a custom pattern or a code search does.
  - That's the case for custom patterns.
- The `legacy_stash()` alert sits in vendored code.
  - Burrow ships it but didn't write it.
  - The best fix is often to stop calling the unsafe function, not to patch someone else's library.
- One grouped Dependabot pull request clears dozens of alerts, but bigger upgrades break more things. Wait for `burrow-tests` to pass before you merge.
- Nobody runs Burrow. The tests run it on a temporary GitHub-hosted runner with read-only access to the repository.
  - Tests show that features still work. Code scanning shows that the vulnerability is gone. A fix needs both.
- Day two ends with a readout that uses the same security overview views as [M7: Security posture review](../07-security-posture-review/README.md).
  - Mean time to remediate is an average, so one slow fix moves it.
- The scoreboard is manual on purpose. The hack is about the habits, not the leaderboard.

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

Each squad repository is a fresh copy of `<your-repo>`, so every squad starts with the same alerts. These rows assume a clean copy of the template, analyzed by default setup with the default query suite. Confirm the counts in the dry run, because alert counts can shift between CodeQL releases and as new advisories appear.

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| Setup | Each squad repository has a `squad` property value, the `burrow-hack` topic, the admin role for its squad team, the event security configuration attached, and default setup `configured`. | Run the status loop in [Setup](#setup).<br>In the organization overview, filter with `topic:burrow-hack`. |
| 1 | Code scanning, six Python alerts per squad repository.<br>Critical: `py/unsafe-deserialization` in `import_passport()` and `py/command-line-injection` in `add_photo()` (security severity 9.8).<br>High: `py/sql-injection` in `search()` (8.8), `py/reflective-xss` in `search()` (7.8) and `py/path-injection` in `photos()` (7.5), all in `app/burrow/views.py`.<br>Also high: `py/sql-injection` in `legacy_stash()` in `app/vendor/cheekpouch/__init__.py`, because default setup analyzes `app/vendor/`.<br>How to confirm each alert is in the [M2: Code Security answer key](../02-code-security/facilitator.md#answer-key). | Code scanning view, `is:open repo:burrow-squad-<squad-name>`. |
| 1 | Secret scanning: one open **GitHub Secret Scanning** alert on `SEEDPAY_API_KEY` in `app/config/__init__.py`. Squad copies start with it open.<br>See the [M1: Secret Protection answer key](../01-secret-protection/facilitator.md#answer-key). | Secret scanning view, `is:open repo:burrow-squad-<squad-name>`. |
| 1 | Secret scanning, made-up tokens: `PANTRY_API_TOKEN` in `app/config/__init__.py` and a token in `app/tests/fixtures/pantry.env`, both `BURROW_` followed by 32 letters and digits.<br>They raise alerts only if you published the optional custom pattern. | With the pattern: alerts under the pattern's name.<br>Without it: search the code for `BURROW_` in the squad repository. |
| 1 | Dependabot, about 70 open alerts: Werkzeug 2.2.2 (10, highest high), Flask 2.2.2 (2, highest high), Jinja2 3.1.2 (5, highest medium) and Pillow 10.1.0 (53, including the critical GHSA-3f63-hfp8-52jq).<br>PyYAML 6.0.2 has none.<br>See the [M3: Supply chain answer key](../03-supply-chain/facilitator.md#answer-key). | Dependabot view, `is:open repo:burrow-squad-<squad-name>`. |
| 2 | Each squad's code campaign lists the six Python alerts from row 1.<br>The secrets campaign lists one SeedPay alert per squad repository, plus the custom pattern alerts if you published the pattern.<br>Each code alert has an assignee from the squad. | Open each campaign from **Security and quality** > **Campaigns** and expand the repositories. |
| 3 | `py/sql-injection` in `search()`: the term is passed as a parameter, for example `LIKE ?`.<br>`py/reflective-xss`: the suggestion text is escaped.<br>`py/path-injection`: `file` stays inside the photo folder, for example with `send_from_directory`.<br>`py/unsafe-deserialization`: passports load with a safe loader such as `yaml.safe_load`.<br>`py/command-line-injection`: the size is validated and the command runs without `shell=True`. | The `burrow-tests` and **Code scanning results** checks pass on the pull request.<br>Each fixed alert is closed as fixed and links to a merged pull request. |
| 3 | `legacy_stash()`: the booking route in `views.py` calls `cheekpouch.lookup()`, the safe replacement, instead of `legacy_stash()`.<br>Patching the vendored function also closes the alert but changes code Burrow doesn't own. Discuss either choice. | The alert is closed as fixed, and `burrow-tests` passed. Its tests look up stays by code. |
| 3 | Dismissals and accepted risks show a reason and a comment in each alert's timeline.<br>All six Python alerts are true positives, so a false positive dismissal is a scoring discussion. | Code scanning view, `is:closed repo:burrow-squad-<squad-name>`, then open each alert. |
| 4 | `SEEDPAY_API_KEY` and `PANTRY_API_TOKEN` read from environment variables, and `pantry.env` no longer holds a token.<br>The SeedPay alert is closed as revoked, with a comment.<br>If you published the custom pattern, both Burrow pantry token alerts are closed as used in tests, with a comment.<br>The `burrow-tests` check passes. Its checkout test runs with an empty key. | Secret scanning view, `is:closed resolution:revoked repo:burrow-squad-<squad-name>`, then `is:closed resolution:used-in-tests repo:burrow-squad-<squad-name>`.<br>A code search for `BURROW_` in the squad repository finds no tokens. |
| 5 | The squad's `.github/dependabot.yml` has a `pip` entry for `/app` with `open-pull-requests-limit: 0` and a group with `applies-to: security-updates`.<br>Dependabot opens one grouped pull request that updates Werkzeug, Flask, Jinja2 and Pillow in `app/requirements.txt`, and may close older single-package pull requests.<br>After the merge, the alerts for those packages close. | **Pull requests** tab, then the Dependabot view filtered by `repo:burrow-squad-<squad-name>`. |
| 5 | The upgrade may fail `burrow-tests`: Werkzeug 3 with Flask 2.2.2 fails with an `ImportError` for `url_quote`.<br>The fix is to raise Flask to a version that supports Werkzeug 3 in the same pull request.<br>Confirm this in the dry run. | The `burrow-tests` log on the Dependabot pull request. |
| 6 | Each readout has numbers from the organization overview filtered by `props.squad:<squad-name>`: closed alerts and mean time to remediate on the **Remediation** tab, open alerts on the **Detection** tab, and campaign progress.<br>Accepted risks have an owner and a revisit date. | Repeat the filter during the readout and compare. |

The maximum score per squad is 135 points with the custom pattern published:

- 70 for code scanning (two critical, four high).
- 20 for secrets (SeedPay plus two Burrow pantry token alerts).
- 45 for Dependabot (Pillow 15, Werkzeug 10, Flask 10, Jinja2 5, plus the grouped bonus).

Without the custom pattern, secrets score 10 and the maximum is 125.

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| `gh repo create` fails with a template error. | `<your-repo>` isn't marked as a template repository. | Run `gh repo edit <your-org>/<your-repo> --template`, then rerun the loop. |
| `gh repo create` rejects `--team`. | `--template` can't be combined with `--team`. | Keep the separate team access call in the setup loop. |
| A call right after `gh repo create` returns 404. | The new repository isn't ready yet. | Wait a few seconds and rerun that line. |
| A squad repository has no alerts on day one. | Repositories created from a template may not pick up the organization's default configuration, or the attach call failed. | Run the status loop in [Setup](#setup).<br>If the status isn't `attached` or `enforced`, attach the configuration again. |
| The attach call returns 409. | Configuration work is already in progress for the organization, configuration changes are blocked for the organization, another organization in the same enterprise is applying configurations, or the organization has reached 25 enablement events in progress. | Wait a few minutes and rerun the attach call once, for all squad repositories together. |
| The default setup call returns 403. | GitHub Code Security isn't enabled on the repository yet, because the configuration is still attaching. | Wait for status `attached` or `enforced`, then rerun the status loop. |
| An organization call returns 403 or 404. | Your `gh` token lacks the organization scope, or you're not an owner. | Run `gh auth refresh -s admin:org`, or ask an organization owner to run setup. |
| Squads see fixes, a `dependabot.yml` or closed alerts that the answer key doesn't expect. | `<your-repo>` holds changes from earlier modules. | Create the squad repositories from a clean copy of the template. |
| The `props.squad:` filter shows nothing. | Repository property filters are in public preview and work only in the organization overview, or the property value is missing. | Check the property value in the setup status.<br>In the alert views, use `repo:burrow-squad-<squad-name>`. |
| Learners can't see the organization overview or other squads' data. | Members see only repositories where they have alert access. | Expected.<br>Squads see their own repository. You see all of them as an owner. |
| A squad can't see its secret scanning alerts. | The squad team has write access. Write access shows only code scanning and Dependabot alerts. | Give the squad team the admin role on its repository, as in the setup loop. |
| The campaign doesn't include the `legacy_stash()` alert. | The campaign filter includes `autofilter:true`, which can hide alerts in vendored library code. | Recreate the campaign without `autofilter:true`.<br>Confirm the behavior in the dry run. |
| A learner can't be a campaign manager. | Campaign managers must be organization owners or security managers. | Keep the facilitator as manager.<br>Squads own alerts through assignees. |
| **Create campaign** is blocked. | The organization already has 10 active campaigns, or the filter selects more than 1,000 alerts. | Close old campaigns, or use one shared code campaign filtered by `topic:burrow-hack`. |
| No secret scanning campaign option. | Secret scanning campaigns are in public preview. | Track secrets with the secret scanning view filtered by `topic:burrow-hack`. |
| A campaign shows no Autofix suggestions yet. | Autofix suggestions for campaign alerts can take a while to generate. | Learners use **Generate fix** on the alert page. |
| Learners can't find where to assign an alert. | The docs describe assigning alerts but this kit hasn't confirmed the "Assignees" label in a campaign. | Confirm the label in the dry run.<br>Fall back to the squad's decision log. |
| No **Generate fix** button. | Agentic autofix is on, so **Assign to Copilot** replaces it, or Autofix can't suggest a fix for the alert. | Turn agentic autofix off for the squad repositories (see the demo below), or use Copilot Chat to draft the fix. |
| There's no "Revoked" option in the "Close as" dropdown menu. | The docs list the close reasons only as filter values and don't print the dropdown labels. | Confirm the label in the dry run and update the step if needed. |
| The SeedPay alert is still open after the merge. | Secret scanning alerts don't close when the secret leaves the code. | Expected.<br>Close it as revoked in Lab 4. |
| `burrow-tests` fails after Lab 4. | The code reads the key without a default value. | Use `os.environ.get("SEEDPAY_API_KEY", "")`.<br>An empty key gives a test receipt. |
| No grouped Dependabot pull request after 30 minutes. | Dependabot hasn't rerun, or `dependabot.yml` has a wrong `directory`. | Check that `directory` is `/app`.<br>As a repository admin, open **Settings** > **Advanced Security** and, under "Dependabot", click **Enable** next to **Grouped security updates**. |
| `burrow-tests` fails on the Dependabot pull request. | The upgrade may pair Werkzeug 3 with Flask 2.2, which imports a removed function. | Raise Flask in `app/requirements.txt` on the same branch.<br>Confirm in the dry run. |
| A pull request has no `burrow-tests` check. | The workflow isn't on the pull request's branch, GitHub Actions is disabled, or the pull request was opened by automation that doesn't start workflows. | Merge the workflow first, then update the branch. Clicking **Ready for review** or pushing a commit also starts the check.<br>Confirm in the dry run that Autofix pull requests run it. |
| Learners ask how to run Burrow. | It refuses to start as an app, on purpose. | Use **Show paths** and the `burrow-tests` log instead. |
| Lab 5 opens version update pull requests too. | `open-pull-requests-limit: 0` is missing. | Add the line and merge.<br>Close the version update pull requests. |
| A squad loses points it expected. | The dismissal had no comment, or the fix had no review from another squad member. | Show the alert timeline or the pull request.<br>The checkpoint tally is final. |
| The organization **Settings** sidebar names the section "Security" instead of "Security and quality". | The docs use both names. | Look for **Advanced Security** in the sidebar.<br>Confirm the name in the dry run. |
| You can't find the delete option for the custom pattern during cleanup. | The docs don't print the label. | Open the pattern under "Custom patterns" and confirm the label in the dry run. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Run the setup a day early and check the answer key rows for Setup and Lab 1 before kickoff.
- Save the campaigns as drafts before kickoff (**Save as** > **Draft campaign**). Publish one live at kickoff to show the details page.
- Keep one demo squad repository. Run **Generate fix** on its `photos()` alert ahead of time and keep the draft pull request open for the Lab 3 walkthrough.
- The day before, merge the Lab 3 test workflow in the demo repository first, then merge a `dependabot.yml`, so the grouped pull request is ready. Show the version changes and the `burrow-tests` log live. Adding the workflow later doesn't start it on a pull request that's already open.
- For a one-day version, run Labs 1 to 4 and a short readout. Skip Lab 5.

### Optional: agentic autofix demo

Run this on day two, after the squads have used **Generate fix**, and only on an organization-owned repository. Agentic autofix isn't available for repositories owned by Enterprise Managed Users.

- Cost: each agent session consumes Code Security AI credits and GitHub Actions minutes.
- Who: an enterprise owner or security manager allows organizations to configure it, then an organization owner or security manager turns it on.
- Scope: the setting changes `<your-org>` and applies to every eligible repository. While it's on, **Assign to Copilot** replaces **Generate fix** for every squad.
- Organizations that used the preview must turn it on again.

Steps:

1. If your enterprise doesn't allow agentic autofix yet, open **Policies** > **Advanced Security** in the enterprise, and for the **Agentic Autofix** policy select **All organizations: Allowed**.
2. In `<your-org>`, open **Settings**, and in the "Security and quality" section click **Advanced Security**, then **Global settings**.
3. Under "Code scanning", set **Agentic Autofix** to **On**.
4. In the demo squad repository, open the squad's campaign.
5. Select one or more open alerts, up to 25.
6. Above the list of alerts, click **Assign to Copilot**.
7. Wait a few minutes for Copilot to open a pull request.
8. Review the pull request with the room. Point out where Copilot says whether it validated the fix.
9. Close the pull request without merging.

Reversal:

1. In `<your-org>` **Global settings**, set **Agentic Autofix** to **Off**.
2. If you changed the enterprise policy for the demo, set it back to **All organizations: Not allowed**.
3. Open an alert in a squad repository and check that **Generate fix** is back.

To keep the demo running longer without affecting the squads, a repository admin can turn it off per repository: **Settings** > **Advanced Security**, then set **Agentic Autofix** to **Off**.

See [Managing access to agentic autofix for code scanning](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/managing-access-to-agentic-autofix-for-code-scanning) and [Fixing alerts in a security campaign](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/remediate-alerts-at-scale/fixing-alerts-in-security-campaign#assigning-alerts-to-copilot).

</details>

## Setup

<details markdown="block">
<summary><strong>Show section</strong></summary>

Scope: setup creates repositories, a custom property and campaigns in `<your-org>`. Every step has a matching step in [Cleanup](#cleanup).

You need:

- Organization owner in `<your-org>`. Owners can define custom properties, set property values, apply security configurations and manage campaigns.
- GitHub Code Security and GitHub Secret Protection for private repositories in `<your-org>`, with licenses for every squad member who commits.
- One team per squad, `<team-slug>`, with the squad's developers and AppSec champion.
- `<your-org>/<your-repo>`: a clean copy of this template, without changes from earlier modules.
- A security configuration for the event that turns on the dependency graph, Dependabot alerts, Dependabot security updates, code scanning default setup, secret scanning and push protection.
  - Use [M4: Rollout at scale](../04-rollout-at-scale/README.md)'s Production – enforced configuration, or create one.
  - Don't use Non-prod – baseline: it turns Code Security off, so default setup can't run.
- The `gh` CLI signed in as an owner, with the organization scope:

  ```bash
  gh auth refresh -s admin:org
  ```

  Run the scripts in a bash shell, for example in a codespace or the devcontainer.

### Create the squad repositories

Run this once, after you fill in the placeholders. `SQUADS` holds one `squad-name:team-slug` pair per squad.

```bash
ORG="<your-org>"
TEMPLATE="<your-org>/<your-repo>"
TOPIC="burrow-hack"
SQUADS="<squad-name>:<team-slug> <squad-name>:<team-slug>"

# Mark your copy as a template repository.
gh repo edit "$TEMPLATE" --template

# Define the squad custom property for the organization.
gh api --method PUT "/orgs/$ORG/properties/schema/squad" \
  -f value_type=string \
  -f description="Burrow hack squad"

# List security configurations, then set CONFIG_ID to the one for the event.
gh api "/orgs/$ORG/code-security/configurations" --jq '.[] | "\(.id) \(.name)"'
CONFIG_ID="<configuration-id>"

ids=()
for pair in $SQUADS; do
  squad="${pair%%:*}"
  team="${pair##*:}"
  repo="burrow-squad-$squad"

  gh repo create "$ORG/$repo" --template "$TEMPLATE" --private
  gh repo edit "$ORG/$repo" --add-topic "$TOPIC"

  gh api --method PUT "/orgs/$ORG/teams/$team/repos/$ORG/$repo" \
    -f permission=admin

  printf '{"properties":[{"property_name":"squad","value":"%s"}]}' "$squad" |
    gh api --method PATCH "/repos/$ORG/$repo/properties/values" --input -

  ids+=(-F "selected_repository_ids[]=$(gh api "/repos/$ORG/$repo" --jq .id)")
done

# Attach the configuration to all squad repositories in one call.
gh api --method POST "/orgs/$ORG/code-security/configurations/$CONFIG_ID/attach" \
  -f scope=selected "${ids[@]}"
```

The property call sends this body. Setting `value` to `null` removes the value.

```json
{
  "properties": [
    { "property_name": "squad", "value": "<squad-name>" }
  ]
}
```

Wait a few minutes, then run the status loop. It prints the configuration status and turns on default setup where it isn't on yet, so alerts exist before day one. Rerun it until every repository shows `configured` and a configuration status of `attached`, or `enforced` for an enforced configuration such as Production – enforced.

```bash
for pair in $SQUADS; do
  repo="burrow-squad-${pair%%:*}"
  echo "== $repo"
  gh api "/repos/$ORG/$repo/code-security-configuration" \
    --jq '"configuration: \(.status) \(.configuration.name)"'
  state=$(gh api "/repos/$ORG/$repo/code-scanning/default-setup" --jq .state)
  if [ "$state" != "configured" ]; then
    gh api --method PATCH "/repos/$ORG/$repo/code-scanning/default-setup" \
      -f state=configured
  else
    echo "default setup: configured"
  fi
done
```

Then check the answer key rows for Setup and Lab 1 in one squad repository.

### Optional: publish the `BURROW_` custom pattern

Without this pattern, no alert finds the made-up `BURROW_` tokens, and you confirm Lab 4 with a code search. Scope: organization-wide. The pattern scans every repository in `<your-org>` with secret scanning turned on, so publish it after the squad repositories have secret scanning.

1. In `<your-org>`, open **Settings**.
2. In the sidebar, click **Advanced Security**, then **Global settings**.
3. Under "Custom patterns", click **New pattern**.
4. In the "Pattern name" field, type:

   ```text
   Burrow pantry token
   ```

5. In the "Secret format" field, type:

   ```text
   BURROW_[A-Za-z0-9]{32}
   ```

6. Click **Save and dry run**.
7. Click **Selected repositories**, then select one squad repository.
8. Click **Run**.
9. Check that the results include `app/config/__init__.py` and `app/tests/fixtures/pantry.env`.
10. Click **Publish pattern**.

### Launch the campaigns

Scope: organization-wide. Campaigns count toward the limit of 10 active campaigns in `<your-org>`, and each campaign holds up to 1,000 alerts. With one code campaign per squad and one shared secrets campaign, the plan fits up to nine squads. For more squads, run one shared code campaign filtered by `topic:burrow-hack`.

Create one code campaign per squad:

1. On GitHub, go to the main page of `<your-org>`.
2. Under the organization name, click the **Security and quality** tab.
3. In the left sidebar, click **Campaigns**.
4. Click **Create campaign**, then click **From code scanning filters**.
5. Filter with:

   ```text
   is:open repo:burrow-squad-<squad-name>
   ```

   Don't add `autofilter:true`.
6. Check that the alerts match the Lab 1 rows of the answer key.
7. Click **Save as**, then click **Publish campaign**.
8. Set "Campaign name" to:

   ```text
   Burrow launch: <squad-name>
   ```

9. In "Short description", paste the challenge brief from the learner guide.
10. Set "Due date" to the end of day two.
11. Under "Campaign managers", add yourself and any co-facilitators who are owners or security managers.
12. In "Contact link", add the event's chat channel.
13. Optionally, under "Automations", select "Create issues for NUMBER repositories in this campaign".
14. Click **Publish campaign**.

Create one shared secrets campaign the same way, with these changes. Secret scanning campaigns are in public preview.

- In step 4, click **From secret scanning filters**.
- In step 5, filter with:

  ```text
  is:open topic:burrow-hack
  ```

- In step 8, name it:

  ```text
  Burrow launch: secrets
  ```

- Skip step 13. Only code campaigns can create issues.

There are no Dependabot campaigns. Track Lab 5 in the Dependabot view filtered by `topic:burrow-hack`.

</details>

## Scoring

<details markdown="block">
<summary><strong>Show section</strong></summary>

Scoring is manual. Tally points from the [rubric in the learner guide](README.md#points-rubric) at each checkpoint in the timing table, and post the totals where every squad can see them. Don't automate it: an automated leaderboard is out of scope for this workshop.

At each checkpoint, for each squad:

1. Open the squad's code campaign and read the campaign progress.
2. In the code scanning view, filter with:

   ```text
   is:closed repo:burrow-squad-<squad-name>
   ```

3. Open each closed alert and read its reason and comment.
4. For each fix, open the linked pull request and check for an approving review from another squad member.
5. In the secret scanning view, filter with:

   ```text
   is:closed repo:burrow-squad-<squad-name>
   ```

6. In the squad repository, search the code for:

   ```text
   BURROW_
   ```

7. In the Dependabot view, filter with:

   ```text
   is:open repo:burrow-squad-<squad-name>
   ```

8. Note which packages still have open alerts.
9. In the organization overview, filter with:

   ```text
   props.squad:<squad-name>
   ```

   Repository property filters are in public preview.
10. Use [Reopened alerts](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-metrics#reopened-alerts) on the **Detection** tab only as a cross-check. It counts alerts that reopened during the selected period and were still open at the end.
11. Check the squad's decision log against the [timelines of open and closed alerts](https://docs.github.com/en/code-security/concepts/security-at-scale/audit-security-alerts#security-alert-timelines) for reopenings since the last checkpoint, or since kickoff for the first tally.
12. Record the points on the scoresheet.

Scoring rules:

- A fix scores full points, a dismissal or accepted risk with an accepted reason scores half, and a dismissal or closure without a comment scores 0.
- A fix means code scanning and Dependabot alerts closed as fixed, and secret alerts closed with the reason in their rubric row.
- A Dependabot package scores only when all of its alerts are closed as fixed.
- A dismissed alert never scores as a fix.
- Deduct 5 points for each reopening, even if the alert closed again. Use the alert link and time to count each reopening only once.
- Deduct 5 points for each new alert from a squad pull request.
- A fix merged without a review from another squad member scores 0.

Scoresheet:

| Squad | Code scanning | Secret scanning | Dependabot | Penalties | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `<squad-name>` | | | | | |

</details>

## Cleanup

<details markdown="block">
<summary><strong>Show section</strong></summary>

Run cleanup after the readouts. Each step names its scope. Set `ORG`, `TEMPLATE`, `SQUADS` and `CONFIG_ID` as in [Setup](#setup) first. If you'll delete the squad repositories, skip steps 3 to 5.

1. Close the campaigns (organization). In **Security and quality** > **Campaigns**, open each Burrow campaign, open the campaign's menu and click **Close campaign**. To drop the history too, click **Delete campaign** instead.
2. If you ran the agentic autofix demo, check that **Agentic Autofix** is **Off** in `<your-org>` **Global settings** (organization). If you changed the enterprise policy, set it back with step 2 of the reversal in [Optional: agentic autofix demo](#optional-agentic-autofix-demo) (enterprise).
3. Remove the `squad` property values (each squad repository):

   ```bash
   for pair in $SQUADS; do
     repo="burrow-squad-${pair%%:*}"
     printf '{"properties":[{"property_name":"squad","value":null}]}' |
       gh api --method PATCH "/repos/$ORG/$repo/properties/values" --input -
   done
   ```

4. Remove team access (each squad repository):

   ```bash
   for pair in $SQUADS; do
     gh api --method DELETE "/orgs/$ORG/teams/${pair##*:}/repos/$ORG/burrow-squad-${pair%%:*}"
   done
   ```

5. Detach the security configuration (each squad repository):

   ```bash
   ids=()
   for pair in $SQUADS; do
     ids+=(-F "selected_repository_ids[]=$(gh api "/repos/$ORG/burrow-squad-${pair%%:*}" --jq .id)")
   done
   gh api --method DELETE "/orgs/$ORG/code-security/configurations/detach" "${ids[@]}"
   ```

6. If you created a security configuration only for the hack, delete it (organization). If you reused an [M4: Rollout at scale](../04-rollout-at-scale/README.md) configuration, skip this step, and run this cleanup before M4's cleanup.

   ```bash
   gh api --method DELETE "/orgs/$ORG/code-security/configurations/$CONFIG_ID"
   ```

7. Archive or delete the squad repositories (each squad repository). To archive, run:

   ```bash
   gh repo archive "$ORG/burrow-squad-<squad-name>" --yes
   ```

   To delete, run this once:

   ```bash
   gh auth refresh -s delete_repo
   ```

   Then run:

   ```bash
   gh repo delete "$ORG/burrow-squad-<squad-name>" --yes
   ```

8. Delete the `squad` property definition (organization), unless you'll reuse it:

   ```bash
   gh api --method DELETE "/orgs/$ORG/properties/schema/squad"
   ```

   This also removes any values that are left.
9. If you published the `BURROW_` custom pattern, delete it (organization) in **Settings** > **Advanced Security** > **Global settings**, under "Custom patterns".
10. Turn off the template flag that setup turned on for `<your-repo>` (repository):

    ```bash
    gh repo edit "$TEMPLATE" --template=false
    ```

</details>
