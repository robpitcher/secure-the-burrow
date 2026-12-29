# M1: Secret Protection: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction | 5 | Every learner has the admin role on `<your-repo>`, an open codespace, and an account that isn't an organization owner or security manager. |
| Lab 1 | 10 | The SeedPay alert is closed as revoked. |
| Lab 2 | 10 | The dry run shows two matches, and two open Burrow internal token alerts appear after publishing. |
| Lab 3 | 15 | The push is blocked, then bypassed. The bypassed alert is closed as used in tests. You show the audit log entry. |
| Lab 4 | 15 | Every learner's bypass request is approved or denied, and the lab files are removed. |
| Debrief | 5 | Learners compare self-service bypass with delegated bypass. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- **Introduction.** Hamsters hide seeds everywhere, and developers hide keys everywhere. GitHub Secret Protection:
  - Finds secrets already in Git history (secret scanning).
  - Stops new ones at push time (push protection).
  - Lets you add your own formats (custom patterns) and reviewers (delegated bypass).
- **Lab 1.**
  - Secret scanning works on history, so the SeedPay key is found even though nobody pushed it today.
  - `inactive` doesn't mean safe: the docs say to make sure no unauthorized access already happened.
  - GitHub checks GitHub tokens by default. Validity checks for partner patterns are a separate setting ("Validity checks" under "Secret Protection").
  - The SeedPay key is a dummy token that GitHub publishes for practice, so there's nothing to revoke. Learners close the alert as if they had revoked a real key.
  - Secret scanning doesn't close alerts on its own, so the close reason and comment are the team's record.
- **Lab 2.**
  - A dry run creates no alerts.
  - Publishing scans the whole Git history on every branch.
  - Patterns use Hyperscan syntax. The default boundaries need a non-alphanumeric character (or the start or end of the file) before and after the match.
  - The optional **Generate with AI** tip doesn't need a Copilot license. AI suggestions vary between runs, so always check one with a dry run before you publish it. Learners keep the given format so their results match the answer key.
  - A repository can have up to 100 custom patterns.
  - Push protection never blocks a value that already has an alert, which is why Labs 3 and 4 each generate a new token.
- **Lab 3.**
  - The bypass reason sets the alert state: **It's used in tests** and **It's a false positive** create closed alerts, and **I'll fix it later** creates an open one.
  - Every bypass emails organization owners, security managers and repository admins who watch the repository.
  - Show the audit log (organization owners only, organization scope, read-only):
    1. In `<your-org>`, click **Settings**.
    2. In the "Archive" section of the sidebar, click **Logs**, then click **Audit log**.
    3. Search for:

       ```text
       action:secret_scanning_push_protection.bypass
       ```

- Push protection for AI-detected secrets and for files uploaded in the web UI are in public preview. This module doesn't use them.
- **Lab 4 setup (facilitator-led).** Do this after Lab 3. Delegated bypass replaces the self-service bypass that Lab 3 needs.
  1. Create `burrow-bypass-reviewers` in `<your-org>` with only facilitators as members. Make it visible, because secret teams can't be added to a bypass list.
  2. Pick one scope:
     - Repository scope (recommended): each learner sets the bypass list on their own copy (learner guide, Lab 4 steps 1 to 7). This changes nothing outside the learners' copies.
     - Organization scope: use this only if the learner copies already have a custom security configuration attached. Attaching a new configuration replaces their security settings.
       1. In `<your-org>`, click **Settings**.
       2. In the "Security" section of the sidebar, select the **Advanced Security** dropdown menu, then click **Configurations**.
       3. Edit the configuration.
       4. Under "Secret scanning", make sure "Push protection" is **Enabled**.
       5. Under "Push protection", to the right of "Bypass privileges", select the dropdown menu, then click **Specific actors**.
       6. Use the **Select actors** dropdown menu to add `burrow-bypass-reviewers`, then click **Save configuration**.

       This disables the repository-level bypass settings on every repository that uses the configuration.
  3. Agree with one volunteer that you'll deny their request, so the room sees both paths.
- **Lab 4 review.**
  1. In `<your-org>`, click the **Security and quality** tab.
  2. In the sidebar, under "Requests", click **Push protection bypass**.
  3. Select the **All statuses** dropdown menu, then click **Open**.
  4. Click a request.
  5. Optionally, add a review comment. It also appears on the alert timeline.
  6. Click **Approve bypass request**, or click **Deny bypass request** for the volunteer.
- **Lab 4 cleanup and reversal.**
  - Repository scope: learners set "Who can bypass push protection for secret scanning" back in step 21. Spot-check a few copies.
  - Organization scope: edit the configuration, set "Bypass privileges" back to its earlier option, then click **Save configuration**.
  - Remove `burrow-bypass-reviewers` after the workshop if no other module uses it.
  - Open requests expire after 7 days, so you don't need to cancel them.
- **Debrief.**
  - Ask who should be on a real bypass list, and what a good bypass comment says.
  - Organization owners and security managers can always bypass, so keep those roles small.

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | One **GitHub Secret Scanning** alert on `SEEDPAY_API_KEY` in `app/config/__init__.py`.<br>SeedPay is fictional, so the slot holds the dummy token from GitHub's [Storing your secrets safely](https://docs.github.com/en/get-started/learning-to-code/storing-your-secrets-safely) tutorial. It never gave access to anything.<br>Confirm the alert name and the validity status in the dry run.<br>Learner copies start with this alert open.<br>After Lab 1, the learner's alert is closed as revoked, with their comment. | **Security and quality** tab, then **Secret scanning**. The alert appears a few minutes after Secret Protection is enabled.<br>To check after closing, filter with `is:closed resolution:revoked`. |
| 2 | A `BURROW_[A-Za-z0-9]{32}` custom pattern matches two fake tokens: `PANTRY_API_TOKEN` in `app/config/__init__.py` and `app/tests/fixtures/pantry.env`.<br>The two values differ, so publishing creates two open Burrow internal token alerts, with validity `unknown`.<br>Push protection won't block either value later, because each already has an alert. | The dry run lists both files. Neither token grants access to anything.<br>After publishing, the **Secret scanning** list shows two Burrow internal token alerts. |
| 3 | The first push is blocked on `app/tests/fixtures/lab3.env` by the Burrow internal token pattern.<br>After **It's used in tests**, there's one new alert, closed as used in tests and marked as bypassed.<br>**It's a false positive** gives a closed false positive alert. **I'll fix it later** gives an open alert.<br>The audit log has one `secret_scanning_push_protection.bypass` event per learner. | Filter with `bypassed:true` (add `is:closed` or `is:open`).<br>Audit log: `action:secret_scanning_push_protection.bypass`. |
| 4 | The push of `app/tests/fixtures/lab4.env` is blocked, and the bypass page offers "Or request bypass privileges".<br>Request status goes from Open to Approved, then to Completed after the learner pushes.<br>A denied request shows Denied, and the learner's commit never reaches GitHub.<br>The audit log shows `secret_scanning_push_protection_request.request`, `.approve`, `.deny` and `.complete` events. | Organization **Security and quality** tab, then **Push protection bypass**, then the **All statuses** dropdown menu.<br>Audit log: `action:secret_scanning_push_protection_request`. |

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| No secret scanning alert after enabling Secret Protection. | The first scan is still running. | Wait a few minutes, then refresh. |
| Labels don't match the GitHub Skills exercise. | The exercise uses older labels, such as **Security**. | Follow the learner guide labels. |
| There's no "Revoked" option in the "Close as" dropdown menu. | The docs list the close reasons only as filter values (revoked, false positive, used in tests, won't fix) and don't print the dropdown labels. | Confirm the label in the dry run and update the step if needed. |
| The SeedPay alert or custom pattern alerts show no validity. | The docs give the status values (`active`, `inactive`, `unknown`) but not the alert view wording. | Confirm the wording in the dry run. Lab 1 works with any status. |
| The dry run finds no matches, or more than two. | The "Secret format" has a typo, or the learner already pushed a lab file. | Retype `BURROW_[A-Za-z0-9]{32}` and click **Save and dry run** again. Extra matches in `lab3.env` or `lab4.env` are expected. |
| The learner can't find **Enable** for the custom pattern's push protection. | The docs say only "click **Enable**". It appears only after a successful dry run and publish. | Confirm where it appears in the dry run. Open the pattern from the "Custom patterns" list. |
| The Lab 3 push isn't blocked. | Repository push protection or the pattern's push protection is off, the value already has an alert, or Windows PowerShell wrote the file as UTF-16. | Check both settings, run the command again for a new token, and use the codespace's bash terminal. |
| The bypass URL shows a 404 page. | Someone other than the pusher opened it. | Sign in as the account that pushed. |
| The second push is still blocked. | More than three hours passed, or the file has a different token. | Open the new URL and bypass again. |
| The bypassed alert isn't in the list. | The default filter shows only open alerts. | Filter with `is:closed bypassed:true`. |
| In Lab 4, the bypass page shows the Lab 3 reasons, not a request. | The learner is an organization owner, a security manager or on the bypass list, or the bypass list wasn't saved. | Use a different account, or check the bypass list. |
| The repository bypass settings are unavailable. | Delegated bypass is set at the organization or enterprise level, which disables the repository setting. | Skip steps 1 to 7. The organization setting applies. |
| `burrow-bypass-reviewers` isn't in the **Add role or team** dialog. | The team is secret. | Make the team visible. If it still doesn't appear, confirm in the dry run whether it needs access to the copy. |
| Learners don't know the default option in the "Who can bypass push protection for secret scanning" dropdown menu. | The docs name only **Specific roles or teams**. | Confirm the default option's name in the dry run and tell learners before step 3. |
| A reviewer can't find the request. | The docs describe only the organization review page. A repository-level path isn't documented. | Review as an organization owner or security manager from the organization **Security and quality** tab. Confirm any repository-level path in the dry run. |
| The learner gets no email. | Notification settings or delay. | Check the request status on the review page, then tell the learner to push. |
| The request expired. | Requests are valid for 7 days. | Push again to get a new URL, then submit a new request. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Enable Secret Protection on the demo copy before the session, so the SeedPay alert is ready. Show where validity appears and close the alert as revoked live.
- Create the custom pattern and run the dry run beforehand. Publish it and enable its push protection live.
- Turn on repository push protection beforehand. Generate the token live, because each demo needs a value that has no alert yet.
- For Lab 4, set the bypass list beforehand. Push from a second test account that isn't an organization owner or on the bypass list, then approve the request live.
- Open the audit log in a second tab, filtered with:

  ```text
  action:secret_scanning_push_protection
  ```

</details>
