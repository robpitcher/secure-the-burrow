# M4: Rollout at scale: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

**Duration:** 90 min (planned). Use the [demo-mode shortcuts](#demo-mode-shortcuts) to prepare before the session. The cleanup after the session (about 15 minutes) isn't counted.

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction and setup check | 5 | An organization owner is present, every learner has shared their GitHub username, and nobody else's repositories are in scope. |
| Lab 1: Prepare the organization | 15 | Every learner is in `burrow-security-managers`, the team holds **Security manager**, the sandbox repositories exist, and every sandbox repository has both property values. |
| Lab 2: Check access and search | 5 | Team members see every sandbox repository in **Coverage**, and the `high` search returns the production repositories. |
| Lab 3: Security configurations | 25 | Production – enforced is enforced on the `high` repositories, Non-prod – baseline is attached to the rest, and Non-prod – baseline is the default for new repositories. |
| Lab 4: Security overview | 20 | Learners filter the **Overview** by `props.criticality` and `props.business-unit`, and find the gaps in **Coverage** and **Risk**. |
| Lab 5: Rollout worksheet | 15 | Each group has a worksheet with criteria, owners, configurations, success measures and one exception with an expiry date. |
| Debrief | 5 | Groups explain their waves and say how they would measure each one in security overview. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Burrow has outgrown its single repository. Bookings, payments and the host portal now live in separate repositories. Each repository's criticality determines which security configuration to apply. A rollout answers three questions: who runs it, which repositories, and when.
- **Lab 1.**
  - Least privilege starts with the rollout team.
  - Security managers get read access to every repository, write access to security alerts, and can create and apply security configurations.
  - They aren't owners: they can't manage custom properties, and they can't change members or billing.
  - That's why an organization owner runs Lab 1, and a volunteer from `burrow-security-managers` should drive Lab 3, with you as the backup.
  - Custom properties are the targeting layer. They record facts a scanner can't guess: how critical a repository is and who owns it.
  - Filling them in is phase 2 of the adoption guide, "Preparing to enable at scale".
  - Without them, every later step is a hand-picked list of repositories.
- **Lab 2.** Check before you roll out: the rollout team sees every repository in scope, and each property search returns the right group. With **Read** base permissions, members can already see private repositories on the organization's **Repositories** tab. Verify the **Security manager** assignment in Lab 1 rather than using repository visibility as proof.
- **Lab 3.**
  - A configuration is a named, reusable set of feature settings.
  - **Not set** keeps a repository's existing setting, so a baseline can add protection without turning anything off.
  - Enforcement stops repository admins from changing the enforced features.
  - The default for new repositories closes the gap for repositories nobody has tagged yet.
  - Read the license summary aloud before **Apply**, because applying a configuration can consume GitHub Secret Protection and GitHub Code Security licenses.
- **Lab 3, scope.** Say out loud which organization and which repositories each click changes. Only the default for new repositories reaches beyond the sandbox set, and cleanup undoes it.
- **Lab 4.**
  - **Overview** shows trends over time, **Risk** shows the alerts open now, and **Coverage** shows which features are on.
  - Repository property filters (`props.`) are in public preview and work only in **Overview**.
  - Summary views count default alerts only, so the numbers can be lower than the alert pages.
- **Lab 5.**
  - The six adoption phases are a sequence, not a checklist: align, prepare, pilot, document, then scale code scanning and secret scanning.
  - Every exception needs a justification, an approver and an expiry date. An exception without an expiry is a permanent gap.

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

- These are the expected results with the sandbox table in the learner guide.
- Alert counts depend on the answer keys for M1: Secret Protection, M2: Code Security and M3: Supply chain, so confirm them during the dry run.

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | `burrow-security-managers` exists, includes every learner and holds one role, **Security manager**. The sandbox repositories exist. Two single-select properties: `criticality` (`high`, `medium`, `low`) and `business-unit` (`bookings`, `payments`, `hosts`, `platform`). Every sandbox repository has both values. | **Settings**, **Organization roles**, **Role assignments**, **Teams** tab, then expand `burrow-security-managers`. **Settings**, **Custom Properties**, **Repository properties**, then the "Set values" tab. |
| 2 | Team members see every sandbox repository in security overview. Searching for `criticality` `high` returns `burrow-bookings` and `burrow-payments`. Searching for `business-unit` `payments` returns `burrow-payments`. | A team member opens **Security and quality**, expands **Insights**, then clicks **Coverage**. Learners use the search on the organization's **Repositories** tab. |
| 3 | Two configurations: Production – enforced and Non-prod – baseline. On the **Repositories** tab, `burrow-bookings` and `burrow-payments` show Production – enforced with the `enforced` status. The others show Non-prod – baseline. Non-prod – baseline is the default for new repositories. No repository shows `failed`. | **Settings**, **Advanced Security**, **Configurations**, then the **Repositories** tab. Filter with `config-status:failed` to check for failures. Run `gh api /orgs/<your-org>/code-security/configurations/defaults --jq '.[] \| {default_for_new_repos, name: .configuration.name}'`. It lists Non-prod – baseline with `all`. |
| 4 | With `props.criticality:high`, **Overview** includes code scanning alerts from the production repositories: the Python alerts in the [M2: Code Security answer key](../02-code-security/facilitator.md#answer-key), plus any C# alerts from `app-csharp/` (M5: CodeQL deep dive material).<br>With `props.criticality:medium,low`, it shows Dependabot alerts but no code scanning alerts.<br>Every repository has the Dependabot alerts in the [M3: Supply chain answer key](../03-supply-chain/facilitator.md#answer-key), about 70 each.<br>Every repository also has one GitHub Personal Access Token alert for the SeedPay key, because each copy of the template carries it ([M1: Secret Protection answer key](../01-secret-protection/facilitator.md#answer-key)). | **Coverage**: code scanning is enabled on the production repositories and not enabled on the rest. Secret scanning, push protection and Dependabot alerts are enabled on all.<br>**Risk**: every sandbox repository is affected by Dependabot alerts, and only the production repositories by code scanning alerts. |
| 5 | Every wave has criteria, an owner, a configuration and a success measure. Every exception has a justification, an approver and an expiry date. A good pilot row: wave 3, `props.criticality:high` and `props.business-unit:payments`, owner from `burrow-security-managers`, Production – enforced, success measured as code scanning enabled on every pilot repository in **Coverage** and no `failed` status. A good exception: `burrow-tube-maze-test` without code scanning, because it's a test repository, approved by the `burrow-security-managers` lead, expiring in 90 days. | Groups share their worksheet in the debrief. |

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| A label in Lab 3 doesn't match the steps. | The security configuration setup UI changed in March 2026, and the docs may lag behind it. | Confirm every Lab 3 label in your organization during the dry run, and update the steps to match. |
| "Secret Protection" and "Code Security" are missing, or there's a single "GitHub Advanced Security features" row. | The license type changes which options appear. With the GitHub Advanced Security bundle, you see the bundle row and the "Secret scanning", "Code scanning" and "Dependency scanning" tables. With GitHub Secret Protection and GitHub Code Security as separate products, you see each product. | Enable the "GitHub Advanced Security features" row for both configurations, then set the "Secret scanning", "Code scanning" and "Dependency scanning" settings to match the Lab 3 tables. Check which products `<your-org>` has before the session. |
| The single-select property has no obvious field for allowed values. | The docs mention allowed values but don't name the field. | Confirm the field label in the dry run. |
| `props.business-unit:payments` returns nothing in **Overview**, or `business-unit` searches fail on the **Repositories** tab. | The docs list `props.CUSTOM_PROPERTY_NAME` but don't show a property name with a hyphen. | Check both filters in the dry run. If the hyphen fails, filter by repository name instead, or recreate the property as `business_unit` and update both guides. |
| `props.criticality:high` in the Lab 3 **Search repositories** bar returns no repositories. | The property values from Lab 1 are missing, or the search syntax changed. | Check the values on the "Set values" tab. Otherwise, search for each sandbox repository by its exact name, one at a time. Never use **Select all** with a name search. |
| Typing `prop` on the organization's **Repositories** tab doesn't offer the property. | The docs describe the suggestion list but not the text it inserts. | Confirm the inserted syntax in the dry run, and show it on screen. |
| The production repositories don't show "Enforced Production – enforced". | The docs list the statuses (`attached`, `attaching`, `enforced`, `removed`, `failed`) but not the exact wording on the **Repositories** tab. | Confirm the wording in the dry run, and update the Lab 3 checkpoint. |
| Learners can't tell which configuration is the default. | The docs don't name the marker on the configurations list. | Confirm the marker in the dry run. The `gh api .../defaults` call in the answer key is the reliable check. |
| The configuration edit page has no way to set the default back to **None**. | The edit docs cover enforcement but not the default. | Use the `gh api -X PUT` call in the cleanup. |
| There's no delete button for a custom property. | The docs don't describe deleting a property in the UI. | Use the `gh api -X DELETE` call in the cleanup. |
| A learner's security overview is empty or shows only a few repositories. | The learner isn't in `burrow-security-managers` yet, or the role assignment hasn't propagated. | Add the learner to `burrow-security-managers`. Ask them to reload the page. |
| Code scanning shows not enabled or failed on a production repository. | GitHub Actions is disabled, or the first analysis is still running. | Filter the **Repositories** tab with `config-status:failed`. If Actions is disabled, allow it for the repository and apply the configuration again. If analysis is still running, use a prepared demo repository with alerts for Lab 4. |
| A Non-prod – baseline repository still shows code scanning. | The repository had code scanning before Lab 3. **Not set** doesn't turn features off. | Use it as a teaching point. To show a clean gap, use a fresh copy of the template. |
| **Apply** is blocked or warns about licenses. | `<your-org>` doesn't have enough GitHub Secret Protection or GitHub Code Security licenses. | Apply to fewer repositories, or leave out the optional `burrow-snack-catalog`. |
| Learners in another module find features already on in their new copy. | Non-prod – baseline is the default for all new repositories in `<your-org>` from Lab 3, "Create the Non-prod – baseline configuration", step 6. | Run cleanup steps 1 to 3 right after Lab 3, before another module creates repositories. |
| A `props.` filter does nothing in **Risk** or **Coverage**. | Repository property filters work only in **Overview**, and they're in public preview. | Use **Overview** for property filters. In **Risk** and **Coverage**, filter by repository name or team. |
| Learners can't find **Coverage** or **Risk**, or the Dependabot card in **Risk**. | Both pages are under **Insights**, which is collapsed in the sidebar. The **Risk** card layout isn't confirmed. | Expand **Insights**. Confirm the **Risk** layout in the dry run, and update Lab 4 step 13. |
| **Overview** counts are lower than the alert pages. | Summary views count default alerts only. | Expected. Open the alert page for the full list. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Lab 1: the organization owner creates the sandbox repositories, `burrow-security-managers` and the learner memberships before the session. They assign the role and create both properties live, and set the values for all but one repository before the session. If no owner can join live, show a team member's **Coverage** view and explain the role.
- Lab 2: run it live. It's read-only.
- Lab 3: create Production – enforced before the session. Create Non-prod – baseline, set the default and apply both configurations live. If default setup is slow, use dry-run repositories that already have alerts.
- Lab 4: run it live. It's read-only, so it's safe for every learner.
- Lab 5: share a half-filled worksheet with the wave 1 and wave 2 rows complete.

</details>

## Organization owner and security manager steps

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Lab 1 in the learner guide has every organization owner step, with its scope. Arrange for an organization owner to run it on screen and to help with cleanup. The facilitator doesn't need to be an owner.
- Before the session, collect each learner's GitHub username so the owner can add them to `burrow-security-managers` in Lab 1.
- Lab 1 gives `burrow-security-managers` read access to every repository in `<your-org>`, not only the sandbox set, until optional cleanup step 8 removes the role.

### Lab 3: Create and apply security configurations

**Scope:** `<your-org>`.

- Organization owners and security managers can create and apply security configurations, so a member of `burrow-security-managers` with the security manager role from Lab 1 can run Lab 3. That's why its click steps are in the learner guide.
- "Create the Production – enforced configuration" and "Create the Non-prod – baseline configuration" add two configurations to `<your-org>`.
- Step 6 of "Create the Non-prod – baseline configuration" makes Non-prod – baseline the default for every new repository in `<your-org>`.
- "Apply the configurations" attaches the configurations to the sandbox repositories only.

Applying a configuration turns features on and can consume licenses. Enforcement stops repository admins in the sandbox repositories from changing those features until you detach the configuration.

**Undo:** right after Lab 3, cleanup steps 1 to 3 reset the default for new repositories. After the session, cleanup step 4 detaches the configurations, and optional cleanup step 6 deletes them.

</details>

## Cleanup

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Run cleanup steps 1 to 3 right after Lab 3. They stop Non-prod – baseline being the default for every new repository in `<your-org>`.
- Run the remaining steps after the session.
- Steps 1 to 4 are required. Steps 6 to 10 are optional.

1. List the configuration IDs:

   ```bash
   gh api /orgs/<your-org>/code-security/configurations --jq '.[] | {id, name}'
   ```

2. Stop Non-prod – baseline being the default. Use the ID of Non-prod – baseline:

   ```bash
   gh api -X PUT /orgs/<your-org>/code-security/configurations/<id>/defaults -f default_for_new_repos=none
   ```

   If `gh` reports a missing scope, run the following, then try again:

   ```bash
   gh auth refresh -s write:org
   ```

3. If Lab 1, "Check the organization and create the team", step 1 recorded a default, restore it: run the same command with the recorded ID and `default_for_new_repos` value.
4. Detach the sandbox repositories. Open **Settings**, **Advanced Security**, **Configurations**, then the **Repositories** tab. Search for:

   ```text
   burrow
   ```

   Select every sandbox repository, select **Apply configuration**, click **No configuration**, then click **No configuration** again. See [Detaching repositories from their security configurations](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/manage-your-coverage/detach-security-configuration).
5. Check **Coverage** to see which features are still enabled. Detaching leaves each feature's setting unchanged, so the sandbox repositories may still [use licenses](https://docs.github.com/en/billing/concepts/product-billing/github-advanced-security).
6. Optional: delete both configurations. Click the configuration name, click **Delete configuration**, then click **Delete configuration** again. See [Deleting a custom security configuration](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/manage-your-coverage/delete-custom-configuration).
7. Optional: delete the custom properties. Run:

   ```bash
   gh api -X DELETE /orgs/<your-org>/properties/schema/criticality
   ```

   Then run:

   ```bash
   gh api -X DELETE /orgs/<your-org>/properties/schema/business-unit
   ```

   If `gh` reports a missing scope, run `gh auth refresh -s` with the scope it names.
8. Optional: remove the role assignment. Open **Settings**, **Organization roles**, **Role assignments**, then the **Teams** tab. Expand `burrow-security-managers`, click **Remove**, then click **Remove** in the pop-up window.
9. Optional: delete the sandbox repositories if they're disposable. See [Deleting a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/deleting-a-repository).
10. Optional: delete `burrow-security-managers` if you created it for this module. See [Deleting a team](https://docs.github.com/en/organizations/organizing-members-into-teams/deleting-a-team).

</details>
