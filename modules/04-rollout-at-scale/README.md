# M4: Rollout at scale

**Outcome:** Plan a rollout across repositories with different requirements.

**Duration:** 90 min

**Audience:** Organization owners, security managers, platform teams

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Prepare the organization](#lab-1-prepare-the-organization) | Give an AppSec team security access without making anyone an owner, and label repositories by risk and owner |
| [Lab 2: Check access and find repositories by property](#lab-2-check-access-and-find-repositories-by-property) | Confirm the AppSec team's access and target repositories as a group |
| [Lab 3: Create and apply security configurations](#lab-3-create-and-apply-security-configurations) | Apply and enforce one set of security settings across many repositories |
| [Lab 4: Tour security overview](#lab-4-tour-security-overview) | See which repositories are protected and where the risk sits |
| [Lab 5: Draft a rollout worksheet](#lab-5-draft-a-rollout-worksheet) | Plan rollout waves, owners and exceptions |

## Before you start

- Required role and settings:
  - An owner of `<your-org>` is available to run Lab 1 and the cleanup.
  - Give the organization owner your GitHub username. Lab 1 adds you to `burrow-security-managers`, the AppSec team for this module.
  - `<your-org>` has GitHub Secret Protection and GitHub Code Security, or the GitHub Advanced Security bundle. Your license type changes the names and order of the settings in Lab 3.
  - GitHub Actions is allowed in the sandbox repositories. Code scanning default setup runs on Actions.
- GitHub Skills: none for this module.

**Repository visibility:** If the organization's **Base permissions** are set to **Read**, organization members can already see its private repositories, even without the **Security manager** role. If base permissions are **None**, members need access granted another way, such as through a team. You don't need to change base permissions for this module.

### The sandbox repository set

Burrow has outgrown its single repository. Bookings, payments and the host portal now live in separate repositories. Each repository's criticality determines which security configuration to apply.

This module uses repositories with different `criticality` values. In Lab 1, the organization owner creates four private copies of this template, plus `burrow-snack-catalog` if needed. The GitHub CLI script creates all five.

Each repository gets property values in Lab 1 and a configuration in Lab 3. Repositories with `criticality` set to `high` get Production – enforced. All others get Non-prod – baseline.

| Repository | `criticality` | `business-unit` | Configuration (Lab 3) |
| --- | --- | --- | --- |
| `burrow-bookings` | `high` | `bookings` | Production – enforced |
| `burrow-payments` | `high` | `payments` | Production – enforced |
| `burrow-host-portal` | `medium` | `hosts` | Non-prod – baseline |
| `burrow-tube-maze-test` | `low` | `platform` | Non-prod – baseline |
| `burrow-snack-catalog` (optional) | `low` | `hosts` | Non-prod – baseline |

## Lab 1: Prepare the organization

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Organization owner-led.** Only organization owners can assign organization roles and create custom properties. The organization owner runs these steps on screen while everyone follows.

**Why it matters**

A rollout stalls when only organization owners can see and change security settings. The security manager role gives an AppSec team read access to every repository, write access to security alerts and control of security settings, without making anyone an owner.

You also can't roll out by risk until you know which repositories carry the risk. Custom properties record facts such as criticality and the owning business unit on each repository. Security configurations, rulesets and security overview can then target a group instead of one repository at a time.

The facilitator coordinates cleanup of everything in this lab with the organization owner.

### Check the organization and create the team

**Scope:** `<your-org>`. These steps create one team.

1. Check for an existing default security configuration:

   ```bash
   gh api /orgs/<your-org>/code-security/configurations/defaults --jq '.[] | {default_for_new_repos, id: .configuration.id, name: .configuration.name}'
   ```

   Expect no output if the command succeeds: the dedicated sandbox organization should have no default security configuration.

   **Stop before step 2 if the command returns a configuration or fails.** Verify that `<your-org>` is the intended sandbox organization. If a configuration exists, confirm with the organization owner that it is safe for Lab 3 to replace the default for new repositories. Continue only after resolving the error or confirming the change is safe. If you proceed with an existing default, save the output for cleanup.

2. Create a team named `burrow-security-managers`. See [Creating a team](https://docs.github.com/en/organizations/organizing-members-into-teams/creating-a-team).
3. Add each learner to `burrow-security-managers`. See [Adding organization members to a team](https://docs.github.com/en/organizations/organizing-members-into-teams/adding-organization-members-to-a-team).

### Create the sandbox repositories

**Scope:** `<your-org>`. These steps create the private sandbox repositories from the sandbox table.

Choose one option. Select it to expand the steps.

<details markdown="block">
<summary><strong>Option 1: Run the script</strong> (Bash and GitHub CLI)</summary>

[`create-sandbox-repos.sh`](create-sandbox-repos.sh) uses GitHub CLI to create all five private repositories, including `burrow-snack-catalog`. You need GitHub CLI signed in, access to the source template, and permission to create private repositories in the destination organization.

1. From the root of your local copy of this workshop repository, run:

   ```bash
   bash modules/04-rollout-at-scale/create-sandbox-repos.sh
   ```

2. Enter the source template as `OWNER/REPO`.
3. Enter the destination sandbox organization name.
4. Check that the destination shown is your dedicated sandbox organization, then type `yes`.

If the script stops partway through, check which repositories already exist. Use Option 2 to create only the missing ones.

</details>

<details markdown="block">
<summary><strong>Option 2: Create the repositories manually</strong> (GitHub UI)</summary>

1. On the main page of this template repository, click **Use this template**.
2. Click **Create a new repository**.
3. Select the **Owner** dropdown menu, then click `<your-org>`.
4. Name the repository:

   ```text
   burrow-bookings
   ```

5. Select **Private**, then click **Create repository from template**.
6. Repeat steps 1 to 5 for each of these names:

   ```text
   burrow-payments
   ```

   ```text
   burrow-host-portal
   ```

   ```text
   burrow-tube-maze-test
   ```

   Optionally, also create:

   ```text
   burrow-snack-catalog
   ```

</details>

#### Check GitHub Actions

1. Check that GitHub Actions is allowed for the sandbox repositories. Code scanning default setup in Lab 3 needs it.

### Assign the security manager role

**Scope:** `<your-org>`.

- One team, `burrow-security-managers`, gets the role.
- Members gain read access to every repository in `<your-org>`, not only the sandbox set.

1. Open the main page of `<your-org>`.
2. Click **Settings**.
3. In the "Access" section of the sidebar, click **Organization roles**.
4. Click **Role assignments**.
5. Click **Assign role**.
6. Search for `burrow-security-managers` and select it.
7. Select the **Security manager** role.
8. Click **Assign role**.
9. Click the **Teams** tab.
10. Expand `burrow-security-managers` to verify the assigned role.

### Create and set custom properties

**Scope:** `<your-org>`. The properties are defined for the whole organization, but you set values on the sandbox repositories only.

1. Open the main page of `<your-org>`.
2. Click **Settings**.
3. In the "Code, planning, and automation" section of the sidebar, click **Custom Properties**.
4. Click **Repository properties**.
5. Click **New property**.
6. In "Name", type:

   ```text
   criticality
   ```

7. In "Description", type:

   ```text
   How much harm a breach would cause
   ```

8. Under "Type", select **Single select**.
9. Add these allowed values:

   ```text
   high
   ```

   ```text
   medium
   ```

   ```text
   low
   ```

10. Leave **Require this property for all repositories** cleared. Selecting it affects every repository in `<your-org>`.
11. Leave **Allow repository actors to set this property** cleared.
12. Click **Save property**.
13. Repeat steps 5 to 12 with this name:

    ```text
    business-unit
    ```

    Use this description:

    ```text
    Team that owns the repository
    ```

    Use these values:

    ```text
    bookings
    ```

    ```text
    payments
    ```

    ```text
    hosts
    ```

    ```text
    platform
    ```

14. Go back to custom properties and click the "Set values" tab.
15. Select only `burrow-bookings`.
16. Click **Edit properties**.
17. Set `criticality` to `high`.
18. Set `business-unit` to `bookings`.
19. Click **Save changes**.
20. Repeat steps 15 to 19 for each other repository, with these values:

    | Repository | `criticality` | `business-unit` |
    | --- | --- | --- |
    | `burrow-payments` | `high` | `payments` |
    | `burrow-host-portal` | `medium` | `hosts` |
    | `burrow-tube-maze-test` | `low` | `platform` |
    | `burrow-snack-catalog` (if created) | `low` | `hosts` |

**You should see…**

- On the **Teams** tab, `burrow-security-managers` holds one role, **Security manager**.
- On the "Set values" tab, every sandbox repository has the `criticality` and `business-unit` values from the sandbox table.

</details>

## Lab 2: Check access and find repositories by property

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Security manager-led.** Members of `burrow-security-managers` run this lab, not the organization owner. Each member checks what the **Security manager** role from Lab 1 lets them see.

**Why it matters**

Before a rollout starts, confirm that the rollout team can see every repository in scope and that the property values select the right repositories. A wrong value puts a repository in the wrong rollout wave.

1. Open the main page of `<your-org>`.
2. Click the **Security and quality** tab.
3. In the sidebar, expand **Insights**, then click **Coverage**.
4. Check that every sandbox repository appears in the list.
5. Go back to the main page of `<your-org>`, then click the **Repositories** tab.
6. In the search bar, type:

   ```text
   prop
   ```

7. Select `criticality` from the list.
8. Type the value, then press Enter:

   ```text
   high
   ```

   The list shows only the `high` repositories.

9. Clear the search bar.
10. Search again with `business-unit` and the value:

    ```text
    payments
    ```

**You should see…**

- If you're in `burrow-security-managers`, **Coverage** shows every sandbox repository. Seeing those repositories on the organization's **Repositories** tab doesn't prove you have the **Security manager** role: you may already have read access through base permissions. To verify the role assignment, use the **Teams** tab under **Role assignments** from Lab 1.
- The `business-unit` search lists only `burrow-payments`. If it returns nothing, tell the facilitator.

</details>

## Lab 3: Create and apply security configurations

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Security manager-led.** A volunteer from `burrow-security-managers` drives while everyone follows on screen. This also confirms that the role from Lab 1 works. If no security manager can drive, the facilitator drives instead.

**Why it matters**

Turning on features one repository at a time is slow, and the settings drift. A security configuration is a named set of feature settings that you apply to many repositories at once. You can enforce it so repository owners can't turn features off, and you can make it the default so new repositories start protected.

### Create the Production – enforced configuration

1. Open the main page of `<your-org>`.
2. Click **Settings**.
3. In the "Security" section of the sidebar, select the **Advanced Security** dropdown menu.
4. Click **Configurations**.
5. In the "Security configurations" section, click **Set up** or **New configuration**.
6. Click **Custom configuration** at the bottom.
7. Name the configuration:

   ```text
   Production – enforced
   ```

8. Describe it as the settings for high-criticality repositories.
9. Set each feature as follows. **Not set** keeps each repository's existing setting.

   | Setting | Production – enforced |
   | --- | --- |
   | "Secret Protection" | Enabled |
   | **Push protection** | Enabled |
   | **Validity checks** | Enabled |
   | "Code Security" | Enabled |
   | **Default setup** (code scanning) | Enabled |
   | **Dependency graph** | Enabled |
   | **Dependabot alerts** | Enabled |
   | **Security updates** | Enabled |
   | All other settings | Not set |

10. Leave **Use as default for newly created repositories** set to **None**.
11. Next to **Enforce configuration**, select **Enforce for repository owners** from the dropdown menu.
12. Click **Save configuration**.

### Create the Non-prod – baseline configuration

1. In the "Security configurations" section, click **New configuration**.
2. Click **Custom configuration** at the bottom.
3. Name the configuration:

   ```text
   Non-prod – baseline
   ```

4. Describe it as the baseline for all other repositories and for new repositories.
5. Set each feature as follows:

   | Setting | Non-prod – baseline |
   | --- | --- |
   | "Secret Protection" | Enabled |
   | **Push protection** | Enabled |
   | **Validity checks** | Not set |
   | "Code Security" | Disabled |
   | **Default setup** (code scanning) | Not set |
   | **Dependency graph** | Enabled |
   | **Dependabot alerts** | Enabled |
   | **Security updates** | Not set |
   | All other settings | Not set |

6. In the "Policy" section, select the **None** dropdown menu next to **Use as default for newly created repositories**, then click **All repositories**. This makes Non-prod – baseline the default for every new repository in `<your-org>`, not only the sandbox set. The facilitator resets it after the lab.
7. Leave **Enforce configuration** set to **Don't enforce**.
8. Click **Save configuration**.

### Apply the configurations

1. Click the **Repositories** tab.
2. In the "Apply configurations" section, paste this filter into the **Search repositories** bar, then press Enter:

   ```text
   props.criticality:high
   ```

3. Check that the list shows only the `high` repositories from the sandbox table, then select the checkbox for each one.
4. Select the **Apply configuration** dropdown menu, then click **Production – enforced**.
5. Review the license summary, then click **Apply**. The summary shows the GitHub Secret Protection and GitHub Code Security licenses that applying the configuration can consume.
6. Clear the search bar, then repeat steps 2 to 5 with this filter. In step 4, click **Non-prod – baseline**.

   ```text
   props.criticality:medium,low
   ```

**You should see…**

- On the **Repositories** tab, the `high` repositories show "Enforced Production – enforced", and the others show Non-prod – baseline.
- Non-prod – baseline is marked as the default for new repositories.
- Within a few minutes, code scanning starts its first analysis on the production repositories.

</details>

## Lab 4: Tour security overview

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

After a rollout, you need to know two things: which repositories are protected, and where the risk sits. Security overview answers both across the organization. Custom property filters let each business unit see its own slice.

Repository property filters are in public preview. They work only in the **Overview** view.

1. Open the main page of `<your-org>`.
2. Click the **Security and quality** tab.
3. On the **Overview** page, review the **Detection** tab. **Overview** shows alert trends over time across the organization.
4. Click the **Remediation** tab.
5. Click the **Prevention** tab.
6. Click the **Detection** tab.
7. In the search box, type the following, then press Enter:

   ```text
   props.criticality:high
   ```

   The dashboard now includes code scanning alerts from the production repositories.

8. Replace the filter with:

   ```text
   props.criticality:medium,low
   ```

   The dashboard shows Dependabot alerts but no code scanning alerts.

9. Replace the filter with:

   ```text
   props.business-unit:payments
   ```

10. In the sidebar, expand **Insights**, then click **Coverage**.
11. In the **Code scanning** card, under **Alerts**, click the **not enabled** count. The Non-prod – baseline repositories show "Needs setup" under **Code scanning**.
12. In the sidebar, under **Insights**, click **Risk**.
13. In the **Dependabot** card, click the **affected** count.

**You should see…** **Risk** lists every sandbox repository as affected by Dependabot alerts, because they all share Burrow's outdated packages.

</details>

## Lab 5: Draft a rollout worksheet

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Configurations are the easy part. The hard part is agreeing who moves when, and who approves exceptions. GitHub's adoption guide splits a rollout into six phases, and this worksheet keeps the waves, owners and exceptions in one place that leaders can review.

**Read first:** [Introduction to adopting GitHub Advanced Security at scale](https://docs.github.com/en/enterprise-cloud@latest/code-security/tutorials/adopting-github-advanced-security-at-scale/introduction-to-adopting-github-advanced-security-at-scale) (GitHub Enterprise Cloud docs). It describes the six phases used in the "Adoption phase" column.

1. Copy the two tables below into a document your group can edit.
2. In wave 1, write your goals and how you'll measure them.
3. For each later wave, add the repositories or a property filter that selects them.
4. Name one owner for each wave.
5. Choose the configuration for each wave.
6. Add at least one exception, with a justification and an expiry date.
7. Share your worksheet in the debrief.

**Rollout waves**

| Wave | Adoption phase | Repositories or criteria | Owner | Configuration | Success measure |
| --- | --- | --- | --- | --- | --- |
| 1 | Align on your rollout strategy and goals | All repositories | | None yet | |
| 2 | Preparing to enable at scale | Every repository has `criticality` and `business-unit` values | | None yet | |
| 3 | Pilot programs | For example, `props.criticality:high` in one business unit | | | |
| 4 | Create internal documentation | Teams in waves 5 and 6 | | | |
| 5 | Rollout and scale code scanning | | | | |
| 6 | Rollout and scale secret scanning | | | | |

**Exceptions**

| Repository | Setting not applied | Justification | Approved by | Expiry date |
| --- | --- | --- | --- | --- |
| | | | | |

**You should see…** A worksheet where every wave has criteria, an owner, a configuration and a success measure you can check in security overview. Every exception has a justification and an expiry date.

</details>

## Next step

[M7: Security posture review](../07-security-posture-review/README.md). Running the hack instead? Go to [M6: Security campaign hack](../06-security-campaign-hack/README.md).

## References

- [Using organization roles](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/using-organization-roles)
- [Creating a team](https://docs.github.com/en/organizations/organizing-members-into-teams/creating-a-team)
- [Adding organization members to a team](https://docs.github.com/en/organizations/organizing-members-into-teams/adding-organization-members-to-a-team)
- [Managing security managers in your organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/managing-security-managers-in-your-organization)
- [Setting base permissions for an organization](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/setting-base-permissions-for-an-organization)
- [Managing custom properties for repositories in your organization](https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization)
- [About GitHub Advanced Security](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security)
- [Creating a custom security configuration](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/create-custom-configuration)
- [Applying a custom security configuration](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/apply-custom-configuration)
- [Filtering repositories in your organization using the repository table](https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/manage-your-coverage/filter-repositories)
- [Security configuration statuses](https://docs.github.com/en/code-security/reference/security-at-scale/configuration-statuses)
- [Security configuration enforcement](https://docs.github.com/en/code-security/reference/security-at-scale/configuration-enforcement)
- [Security overview](https://docs.github.com/en/code-security/concepts/security-at-scale/security-overview)
- [Viewing security insights](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/viewing-security-insights)
- [Assessing adoption of security features](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/assessing-adoption-code-security)
- [Assessing the security risk of your code](https://docs.github.com/en/code-security/how-tos/view-and-interpret-data/analyze-organization-data/assessing-code-security-risk)
- [Available filters for security overview](https://docs.github.com/en/code-security/reference/security-at-scale/overview-dashboard-filters) (repository property filters are in public preview)
- [Introduction to adopting GitHub Advanced Security at scale](https://docs.github.com/en/enterprise-cloud@latest/code-security/tutorials/adopting-github-advanced-security-at-scale/introduction-to-adopting-github-advanced-security-at-scale) (GitHub Enterprise Cloud docs)
- [Creating a repository from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)

Last verified: 2026-12-23
