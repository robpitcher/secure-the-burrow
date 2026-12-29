# M1: Secret Protection

**Outcome:** Use GitHub Secret Protection to triage a leaked secret, find Burrow's own tokens, and block new secrets before they land.

**Duration:** 60 min

**Audience:** AppSec, repository admins, developers

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Turn on Secret Protection and close the SeedPay alert](#lab-1-turn-on-secret-protection-and-close-the-seedpay-alert) | Triage a leaked key and close its alert with the right reason |
| [Lab 2: Create a custom pattern for Burrow tokens](#lab-2-create-a-custom-pattern-for-burrow-tokens) | Find secrets that only your organization uses, and test the pattern before it creates alerts |
| [Lab 3: Get blocked by push protection](#lab-3-get-blocked-by-push-protection) | See how a push with a secret gets blocked, and what a bypass records |
| [Lab 4: Request a bypass from reviewers](#lab-4-request-a-bypass-from-reviewers) | Send push protection bypasses to a reviewer team for a second opinion |

## Before you start

- Required role and settings:
  - You have the admin role on `<your-repo>`, your copy of the Burrow template in `<your-org>`.
  - `<your-org>` can use GitHub Secret Protection.
  - You have a codespace open on `<your-repo>`. Labs 3 and 4 use its terminal.
  - You use an account that isn't an organization owner or security manager. Those roles can always bypass push protection, so Lab 4 won't work for them.
  - Your facilitator handles the organization-owner steps: the reviewer team in Lab 4 and the audit log.
- GitHub Skills: [introduction-to-secret-scanning](https://github.com/skills/introduction-to-secret-scanning). The exercise still uses older labels, such as **Security** for the **Security and quality** tab.

## Lab 1: Turn on Secret Protection and close the SeedPay alert

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Burrow's checkout calls SeedPay, and someone committed its key to a config file. Secret scanning finds keys like this in your Git history, and validity checks tell you whether a key still works. Closing an alert with the right reason keeps a record of what you did about it.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. To the right of "Secret Protection", click **Enable**.
4. Review the impact, then click **Enable Secret Protection**.
5. Wait a few minutes while GitHub scans the repository.
6. Click the **Security and quality** tab.
7. In the left sidebar, under "Vulnerability alerts", click **Secret scanning**.
8. Click the GitHub Secret Scanning alert. SeedPay is fictional, so its key is a dummy token that GitHub publishes for practice. It never gave access to anything.
9. Check where the secret was found: `SEEDPAY_API_KEY` in `app/config/__init__.py`.
10. Look for the secret's validity in the alert view.
    - `active` means the secret still works, and `inactive` means it doesn't.
    - `unknown` means GitHub can't tell. Treat those secrets as possibly active.
11. In a real leak, you'd revoke the key with its provider now. For this lab, treat the SeedPay key as revoked. Select the "Close as" dropdown menu, then click "Revoked".
12. In the "Comment" field, type `SeedPay key was revoked with the provider.`
13. Click **Close alert**.

**You should see…** The alert moves to the closed list with the revoked reason and your comment.

</details>

## Lab 2: Create a custom pattern for Burrow tokens

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Burrow issues its own internal tokens, and no provider pattern knows their format. A custom pattern teaches secret scanning to find them. A dry run shows what the pattern matches before it creates any alerts.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. Under "Secret Protection", to the right of "Custom patterns", click **New pattern**.
4. In the "Pattern name" field, type:

   ```text
   Burrow internal token
   ```

5. In the "Secret format" field, type:

   ```text
   BURROW_[A-Za-z0-9]{32}
   ```

   > [!TIP]
   > **Optional: try the AI generator.** Before you type the format, click **Generate with AI** at the top right of the form.
   >
   > 1. In the "I want a regular expression that" field, type:
   >
   >    ```text
   >    matches the uppercase text BURROW_ followed by exactly 32 characters, where each character is an uppercase letter (A-Z), a lowercase letter (a-z) or a digit (0-9)
   >    ```
   >
   > 2. In the "Examples of what I'm looking for" field, paste the token value from `app/tests/fixtures/pantry.env`.
   > 3. Click **Generate suggestions**, then click a suggestion to read what it matches.
   > 4. Compare it with `BURROW_[A-Za-z0-9]{32}`, then close the panel.
   >
   > Keep `BURROW_[A-Za-z0-9]{32}` in the "Secret format" field for the rest of this lab, so your results match the steps.
6. Type anything for a test string, then click **Save and dry run**.
7. When the dry run finishes, review the results. It finds two matches for `PANTRY_API_TOKEN`: one in `app/config/__init__.py` and one in `app/tests/fixtures/pantry.env`. Both tokens are made up.
8. Click **Publish pattern**.
9. To turn on push protection for this pattern, click **Enable**.
10. Click the **Security and quality** tab.
11. In the left sidebar, under "Vulnerability alerts", click **Secret scanning**.

**You should see…**

- After you publish, GitHub scans your whole Git history, and two open Burrow internal token alerts appear.
- GitHub can't check custom patterns, so their validity is `unknown`.
- Push protection won't block these two values later, because they already have alerts.

</details>

## Lab 3: Get blocked by push protection

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Alerts tell you about a leak after the secret is already in Git. Push protection blocks the push before the secret lands, and anyone who bypasses it leaves a reason and an audit record.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. In the "Secret Protection" section, to the right of "Push protection", click **Enable**. If push protection is already on, go to the next step.
4. In your codespace terminal, run this command. It writes a new made-up token in the format `BURROW_<32 letters and digits>` to a new file.

   ```bash
   python -c "import secrets,string; print('LAB3_TOKEN=BURROW_' + ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32)))" > app/tests/fixtures/lab3.env
   ```

5. Stage the file:

   ```bash
   git add app/tests/fixtures/lab3.env
   ```

6. Commit it:

   ```bash
   git commit -m "Add a pantry token for tests"
   ```

7. Push it:

   ```bash
   git push
   ```

8. Read the error message. Push protection blocked the push and printed a URL. The message names the Burrow internal token pattern and your new file.
9. Open the URL in your browser, signed in as the account that pushed.
10. Click **It's used in tests**.
11. Click **Allow me to push this secret**.
12. Within three hours, push again:

    ```bash
    git push
    ```

13. Click the **Security and quality** tab.
14. In the left sidebar, under "Vulnerability alerts", click **Secret scanning**.
15. In the search bar, replace the filter with:

    ```text
    is:closed bypassed:true
    ```

16. Click the Burrow internal token alert for `app/tests/fixtures/lab3.env`.

**You should see…**

- After the bypass, the second push succeeds.
- The new alert is closed as used in tests, and it shows that push protection was bypassed. If you had picked **I'll fix it later**, the alert would stay open.
- Your facilitator shows the matching `secret_scanning_push_protection.bypass` entry in the audit log, because only organization owners can see it.

</details>

## Lab 4: Request a bypass from reviewers

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

By default, anyone with write access can bypass push protection on their own. Delegated bypass sends each bypass to a reviewer team instead, so a second person decides whether the secret can go in.

**Facilitator-led:** Your facilitator creates `burrow-bypass-reviewers`, the team that reviews bypass requests, and tells you the scope. If they set it for the whole organization, skip steps 1 to 7.

1. In `<your-repo>`, click **Settings**.
2. In the "Security and quality" section of the sidebar, click **Advanced Security**.
3. Under "Push protection", to the right of "Who can bypass push protection for secret scanning", select the dropdown menu. Note the current option, because you'll set it back in step 21.
4. Click **Specific roles or teams**.
5. Under "Bypass list", click **Add role or team**.
6. Select `burrow-bypass-reviewers`. Don't select **Exempt**.
7. Click **Add selected**.
8. In your codespace terminal, run this command. It writes another new made-up token to a new file. The Lab 3 token already has an alert, so push protection won't block it again.

   ```bash
   python -c "import secrets,string; print('LAB4_TOKEN=BURROW_' + ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32)))" > app/tests/fixtures/lab4.env
   ```

9. Stage the file:

   ```bash
   git add app/tests/fixtures/lab4.env
   ```

10. Commit it:

    ```bash
    git commit -m "Add another pantry token for tests"
    ```

11. Push it:

    ```bash
    git push
    ```

12. Open the URL from the error message. The bypass page offers a request instead of the Lab 3 reasons.
13. Under "Or request bypass privileges", type a comment, for example:

    ```text
    Made-up token for the M1 lab.
    ```

14. Click **Submit request**.
15. Tell your facilitator that your request is waiting.
16. Check your email for a reply that says your request was **approved** or **denied**.
17. If it was approved, push again:

    ```bash
    git push
    ```

18. If it was denied, undo the commit and delete the file:

    ```bash
    git reset HEAD~1 && rm app/tests/fixtures/lab4.env
    ```

19. Delete the lab files:

    ```bash
    git rm --ignore-unmatch app/tests/fixtures/lab3.env app/tests/fixtures/lab4.env
    ```

20. Commit and push the cleanup:

    ```bash
    git commit -m "Remove lab tokens" && git push
    ```

21. If you did steps 1 to 7, set "Who can bypass push protection for secret scanning" back to the option you noted in step 3.

**You should see…**

- Your request stays open until a reviewer approves or denies it. Requests that nobody reviews expire after 7 days.
- If it's approved, your second push succeeds.
- If it's denied, the commit never reaches GitHub.

</details>

## Next step

[M2: Code Security](../02-code-security/README.md)

## References

- [Enabling secret scanning for your repository](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/detect-secret-leaks/enable-secret-scanning)
- [Viewing and filtering alerts from secret scanning](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/viewing-alerts)
- [Evaluating alerts from secret scanning](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/evaluating-alerts)
- [Resolving alerts from secret scanning](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts)
- [Defining custom patterns for secret scanning](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/customize-leak-detection/define-custom-patterns)
- [Generating regular expressions for custom patterns with AI](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/customize-leak-detection/generating-regular-expressions-for-custom-patterns-with-ai)
- [Custom patterns reference](https://docs.github.com/en/code-security/reference/secret-security/custom-patterns)
- [Enabling push protection for your repository](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection)
- [Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
- [Working with push protection from the command line](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-on-the-command-line)
- [About secret scanning alerts](https://docs.github.com/en/code-security/concepts/secret-security/about-alerts)
- [Delegated bypass for push protection](https://docs.github.com/en/code-security/concepts/secret-security/delegated-bypass)
- [Enabling delegated bypass for push protection](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/manage-bypass-requests/enable-delegated-bypass)
- [Reviewing requests to bypass push protection](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/manage-bypass-requests/review-bypass-requests)
- [Reviewing the audit log for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization)
- [Audit log events for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization)

Last verified: 2026-12-21
