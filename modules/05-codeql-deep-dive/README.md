# M5: CodeQL deep dive

> [!WARNING]
> 🚧 This module hasn't had its first dry run yet. Some steps or GitHub UI labels may not match. If something differs, open an issue in this repository.

**Outcome:** Explain how CodeQL configuration affects results.

**Duration:** --

**Audience:** AppSec engineers, security champions, senior developers

## What you'll learn

| Lab | What you'll learn |
| --- | --- |
| [Lab 1: Build a CodeQL database with the CLI](#lab-1-build-a-codeql-database-with-the-cli) | Run CodeQL on your own machine and read the results |
| [Lab 2: Switch to advanced setup](#lab-2-switch-to-advanced-setup) | Move from default setup to a workflow file you control |
| [Lab 3: Tune the analysis with a config file](#lab-3-tune-the-analysis-with-a-config-file) | Choose which files and queries CodeQL uses, and see how that changes your alerts |
| [Lab 4: Write a custom query](#lab-4-write-a-custom-query) | Turn a team coding rule into a CodeQL query |
| [Lab 5: Bring the vendored finding back with a model pack](#lab-5-bring-the-vendored-finding-back-with-a-model-pack) | Teach CodeQL about a risky function without scanning its code |
| [Lab 6: Publish your query pack and use it in code scanning](#lab-6-publish-your-query-pack-and-use-it-in-code-scanning) | Share your query and run it on every code scan |
| [Lab 7: Find the pattern across repositories with variant analysis](#lab-7-find-the-pattern-across-repositories-with-variant-analysis) | Run one query across many repositories to see how far a problem has spread |
| [Lab 8 (optional): Compiled languages and build modes](#lab-8-optional-compiled-languages-and-build-modes) | Compare C# results with and without a build |

## Before you start

- Required role and settings: Admin role on `<your-repo>`, your copy of the Burrow template in `<your-org>`. GitHub Actions is enabled. You finished Lab 1 in [M2: Code Security](../02-code-security/README.md), so CodeQL default setup is on, and the `legacy_stash()` alert in `app/vendor/cheekpouch/__init__.py` is still open.
- Tools: Git, Visual Studio Code with the CodeQL extension (signed in to GitHub), and a terminal. You only need Python 3.12 if you want to run Burrow.
- CodeQL CLI: the workshop dev container and codespaces already include CodeQL CLI 2.27.7 on the `PATH`. If you work outside the dev container, download the CodeQL bundle (`codeql-bundle-<platform>.tar.zst`) from the [codeql-action releases](https://github.com/github/codeql-action/releases), extract it, and add the `codeql` folder to your `PATH`. Run this to check:

  ```shell
  codeql version
  ```

  The bundle includes the standard query packs.
- Lab 8 (optional): the .NET 10 SDK, which the dev container includes. You need it only to run the C# API yourself. The lab's builds run on GitHub.
- A local clone of `<your-repo>`:

  ```shell
  git clone https://github.com/<your-org>/<your-repo>.git
  ```

  The labs keep CodeQL databases and output files next to the clone (`../`), not inside it.
- Lab 6: permission to publish packages to `<your-org>`. Org owners can limit who creates packages, so check with your facilitator.
- Lab 7: a list of other Burrow copies in `<your-org>` that have CodeQL code scanning set up, from your facilitator.
- GitHub Skills (optional refresher): [introduction-to-codeql](https://github.com/skills/introduction-to-codeql)

## Lab 1: Build a CodeQL database with the CLI

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Code scanning runs the same CodeQL engine that you can run on your own machine. A local database lets you rerun queries in seconds and test changes before they reach a workflow. SARIF is the format code scanning uploads, so a local run shows what GitHub would see.

1. Open a terminal in the root of your clone of `<your-repo>`.
2. Get the latest default branch, including any fix you merged in M2: Code Security:

   ```shell
   git pull
   ```

3. Create a Python database. Python doesn't need a build command.

   ```shell
   codeql database create ../burrow-db --language=python
   ```

4. Wait for the message `Successfully created database`.
5. Run the standard code scanning suite and save the results as SARIF:

   ```shell
   codeql database analyze ../burrow-db codeql/python-queries:codeql-suites/python-code-scanning.qls --format=sarif-latest --output=../burrow.sarif
   ```

6. Run the same analysis with CSV output. It reuses the saved results, so it's quick.

   ```shell
   codeql database analyze ../burrow-db codeql/python-queries:codeql-suites/python-code-scanning.qls --format=csv --output=../burrow.csv
   ```

7. Open `../burrow.csv`. Each line is one alert: the rule name, its description, severity, message, file and location.
8. On GitHub, open `<your-repo>`.
9. Click the **Security and quality** tab.
10. In the left sidebar, click **Code scanning**.
11. Match each line in `burrow.csv` with an open Python alert. Every line matches an open alert on GitHub.

**You should see…**

- Six lines in `burrow.csv`, the same six Python alerts as Lab 1 in M2: Code Security.
- Five are in `app/burrow/views.py`, and the sixth is "SQL query built from user-controlled sources" in `legacy_stash()` in `app/vendor/cheekpouch/__init__.py`.
- If you merged the Lab 3 fix in M2: Code Security, there are five lines, because the `photos()` alert is gone.

</details>

## Lab 2: Switch to advanced setup

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Default setup is quick, but you can't change much about it. Advanced setup puts a CodeQL workflow file in your repository, so you control config files, extra query packs and build steps. The rest of this module builds on that file.

1. On GitHub, open `<your-repo>`.
2. Click **Settings**.
3. In the "Security and quality" section of the sidebar, click **Advanced Security**.
4. To the right of "CodeQL analysis", select the **...** menu.
5. Click **Switch to advanced**.
6. In the pop-up window, click **Disable CodeQL**.
7. If the workflow editor doesn't open, to the right of "CodeQL analysis", select **Set up**.
8. If you did step 7, click **Advanced**.
9. In the workflow editor, find the `matrix` section. Check that it lists `python` and `csharp`, each with `build-mode: none`.
10. Check that every `uses: github/codeql-action/...` line ends in `@v4`. Change any `@v3` to `@v4`.
11. Check that the `permissions` section includes `packages: read`. If it doesn't, add it. Lab 6 needs it.
12. Click **Commit changes...**.
13. In the commit message box, type:

    ```text
    Switch CodeQL to advanced setup
    ```

14. Choose to commit directly to the default branch.
15. Click **Commit new file**.
16. Click the **Actions** tab.
17. Open the CodeQL workflow run that your commit started.
18. Wait for the Python job and the C# job to finish.
19. Click the **Security and quality** tab.
20. In the left sidebar, click **Code scanning**.

**You should see…**

- A CodeQL workflow file, usually `.github/workflows/codeql.yml`, on the default branch.
- Its run has a Python job and a C# job, and both pass.
- The same Python alerts are open as in Lab 1.
- C# alerts in `app-csharp/` are material for Lab 8.

</details>

## Lab 3: Tune the analysis with a config file

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A config file decides which files CodeQL reads and which queries it runs, so it changes your alert count as much as the code does. Ignored paths and query filters hide findings from everyone, so every line needs a reason you can defend. Default setup can use a config file too, when the `github-codeql-config-file` repository property is set.

1. In your clone, get the workflow file from Lab 2:

   ```shell
   git pull
   ```

2. Create the file `.github/codeql/codeql-config.yml` with this content:

   ```yaml
   name: Burrow CodeQL config

   paths-ignore:
     - app/vendor

   queries:
     - uses: security-extended

   query-filters:
     - exclude:
         id: py/reflective-xss
   ```

3. Open the CodeQL workflow file in `.github/workflows/`.
4. In the "Initialize CodeQL" step, add the `config-file` line under `with:`. Keep the same indentation as the lines above it.

   <!-- {% raw %} -->
   ```yaml
         with:
           languages: ${{ matrix.language }}
           build-mode: ${{ matrix.build-mode }}
           config-file: ./.github/codeql/codeql-config.yml
   ```
   <!-- {% endraw %} -->

5. Stage both files:

   ```shell
   git add .github
   ```

6. Commit them:

   ```shell
   git commit -m "Add a CodeQL config file"
   ```

7. Push the commit:

   ```shell
   git push
   ```

8. On GitHub, click the **Actions** tab.
9. Wait for the CodeQL run to finish.
10. Click the **Security and quality** tab.
11. In the left sidebar, click **Code scanning**.
12. Count the open alerts in `app/burrow/` and `app/vendor/`. There are four open Python alerts, or three if you merged the Lab 3 fix in M2: Code Security.
13. In the search box above the alert list, filter with:

    ```text
    is:closed
    ```

14. Open each alert that this run closed, and decide which line in the config file closed it.
    - The `legacy_stash()` alert closed because `app/vendor` is ignored.
    - The "Reflected server-side cross-site scripting" alert closed because the filter excludes `py/reflective-xss`.
15. In `.github/codeql/codeql-config.yml`, delete the `query-filters` block.
16. Commit the change:

    ```shell
    git commit -am "Remove the CodeQL query filter"
    ```

17. Push the commit:

    ```shell
    git push
    ```

18. Wait for the CodeQL run to finish.
19. In **Code scanning**, count the open alerts in `app/burrow/` and `app/vendor/` again. The cross-site scripting alert is open again: five open alerts, or four with the fix.

**You should see…**

- Five open Python alerts, or four if you merged the Lab 3 fix in M2: Code Security.
- The "Reflected server-side cross-site scripting" alert is open again.
- The `legacy_stash()` alert is still closed, because `app/vendor` is ignored.
- The security-extended suite added no new alerts for Burrow.

</details>

## Lab 4: Write a custom query

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

The standard queries know common libraries, not your team's rules. Burrow's rule is "don't call `cheekpouch.legacy_stash()`, use `cheekpouch.lookup()`", and a short custom query can check it on every scan. Writing the query against a local database gives you results in seconds.

1. Open your clone in VS Code.
2. Open the Command Palette.
3. Run this command:

   ```text
   CodeQL: Choose Database from Folder
   ```

4. Select the `burrow-db` folder from Lab 1.
5. In your clone, create the folder `codeql/burrow-queries`.
6. Create `codeql/burrow-queries/qlpack.yml` with this content. Replace `<your-org>` and `<your-repo>` with their names in lowercase. Your copy's name keeps your pack apart from other learners' packs in Lab 6.

   ```yaml
   name: <your-org>/<your-repo>-queries
   version: 0.0.1
   dependencies:
     codeql/python-all: "*"
   ```

7. In a separate terminal opened at `codeql/burrow-queries`, install the pack's dependencies. Use your original terminal at the clone root for all subsequent commands:

   ```shell
   codeql pack install
   ```

8. Create `codeql/burrow-queries/LegacyStash.ql` with this skeleton:

   ```ql
   /**
    * @name Call to deprecated cheekpouch.legacy_stash()
    * @description <Say why the call is risky and what to use instead.>
    * @kind problem
    * @problem.severity <error, warning or recommendation>
    * @security-severity <a score from 0.0 to 10.0>
    * @precision <high, medium or low>
    * @id burrow/legacy-stash-call
    * @tags security
    */

   import python
   import semmle.python.ApiGraphs

   from API::CallNode call
   where call = API::moduleImport("<module>").getMember("<member>").getMember("<function>").getACall()
   select call, "<Alert message>"
   ```

9. Fill in `<module>`, `<member>` and `<function>`. Burrow imports the library with `from vendor import cheekpouch`. A module name in `moduleImport()` can't contain dots.
10. Fill in the alert message and the metadata placeholders.
11. Right-click in the query editor and select **CodeQL: Run Query on Selected Database**.
12. In the results view, click the result to open the code.
13. Optional: run the query from the CLI instead:

    ```shell
    codeql database analyze ../burrow-db codeql/burrow-queries/LegacyStash.ql --format=csv --output=../legacy-stash.csv
    ```

14. Stage the query pack:

    ```shell
    git add codeql
    ```

15. Commit it:

    ```shell
    git commit -m "Add the legacy_stash query"
    ```

16. Push the commit:

    ```shell
    git push
    ```

**You should see…**

- One result: the `cheekpouch.legacy_stash(db, code.upper())` call in `booking()` in `app/burrow/views.py`.
- There's no result in `app/vendor/`.
- Calls to `cheekpouch.lookup()` aren't flagged.

</details>

## Lab 5: Bring the vendored finding back with a model pack

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

Lab 3 stopped CodeQL from reading `app/vendor`, so it no longer knows that `legacy_stash()` builds SQL from its input, but `/bookings/<code>` is still injectable. A model pack describes the risky argument as a SQL sink, so the standard queries flag the call in Burrow's own code without analyzing the vendored code. CodeQL model packs are in public preview, and the Python data-extension format is in beta.

1. In your clone, run:

   ```shell
   git pull
   ```

2. Create a database that uses your config file:

   ```shell
   codeql database create ../burrow-db-ignore --language=python --codescanning-config=.github/codeql/codeql-config.yml
   ```

3. Analyze it without a model pack. With no query argument, the queries come from the config file.

   ```shell
   codeql database analyze ../burrow-db-ignore --format=csv --output=../no-model.csv --rerun
   ```

4. Create the folder `.github/codeql/extensions/burrow-models/models`.
5. Create `.github/codeql/extensions/burrow-models/codeql-pack.yml` with this content. Replace `<your-org>` with your org name in lowercase.

   ```yaml
   name: <your-org>/burrow-models
   version: 0.0.1
   library: true
   extensionTargets:
     codeql/python-all: '*'
   dataExtensions:
     - models/**/*.yml
   ```

6. Create `.github/codeql/extensions/burrow-models/models/cheekpouch.model.yml` with this skeleton:

   ```yaml
   extensions:
     - addsTo:
         pack: codeql/python-all
         extensible: sinkModel
       data:
         - ["<module>", "<path to the argument>", "<kind>"]
   ```

7. Fill in the row:
   - `<module>` is the top-level module that Burrow imports.
   - `<path to the argument>` starts with `Member[...]` for each name after the module, then `Argument[...]` for the argument that ends up in the SQL. Positions count from 0, `name:` matches a keyword argument, and you can list both with a comma.
   - `<kind>` for SQL is `sql-injection`.
8. Analyze again with the model pack:

   ```shell
   codeql database analyze ../burrow-db-ignore --format=csv --output=../with-model.csv --rerun --model-packs=<your-org>/burrow-models --additional-packs=.github/codeql/extensions
   ```

9. Compare `../no-model.csv` with `../with-model.csv`.
   - `no-model.csv` has five lines, or four if you merged the Lab 3 fix in M2: Code Security.
   - `with-model.csv` has one more line: "SQL query built from user-controlled sources" at the `legacy_stash(db, code.upper())` call in `booking()` in `app/burrow/views.py`.
10. Stage the model pack:

    ```shell
    git add .github/codeql/extensions
    ```

11. Commit it:

    ```shell
    git commit -m "Add the cheekpouch model pack"
    ```

12. Push the commit:

    ```shell
    git push
    ```

13. On GitHub, wait for the CodeQL run to finish.
14. In **Code scanning**, open the new "SQL query built from user-controlled sources" alert in `app/burrow/views.py`.
15. Click **Show paths**. The path goes from the `code` route parameter to the `legacy_stash()` call.
16. Optional: in VS Code, run this command from the Command Palette and select `burrow-db-ignore`:

    ```text
    CodeQL: Choose Database from Folder
    ```

17. Optional: run this command from the Command Palette:

    ```text
    CodeQL: Open Model Editor (Beta)
    ```

18. Optional: find `legacy_stash` in the list of methods from `vendor`.
19. Optional: set "Model Type" to "Sink".
20. Optional: set "Input" to the `code` argument.
21. Optional: set "Kind" to `sql-injection`.
22. Optional: click **Save all**.
23. Optional: compare the files the editor saved under `.github/codeql/extensions/` with your row.
24. Optional: delete the editor's folder, so you don't commit two model packs.

**You should see…**

- `with-model.csv` has one more line than `no-model.csv`.
- On GitHub, the "SQL query built from user-controlled sources" alert is open at the `legacy_stash()` call in `booking()`.
- **Show paths** goes from the `code` route parameter to the `legacy_stash()` call.
- There's still no alert in `app/vendor/`.

</details>

## Lab 6: Publish your query pack and use it in code scanning

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A query in one clone protects one repository. Publishing it as a CodeQL pack to the GitHub Container registry lets code scanning run it in any repository you give access to the package. In this lab, you'll publish from the CodeQL CLI with a short-lived personal access token (classic) and delete it right after publishing.

1. Open [GitHub's classic token form with `write:packages` selected](https://github.com/settings/tokens/new?scopes=write:packages).

   Selecting `write:packages` by hand also selects `repo` by default. This lab doesn't need that access.
2. In the "Note" field, type:

   ```text
   burrow pack publish
   ```

3. Under **Expiration**, choose the shortest period available.
4. Under "Select scopes", check that **write:packages** is selected.
5. Check that **repo** is not selected. If it is selected, don't generate the token. Reopen the link in step 1.
6. Click **Generate token**.
7. Copy the token.
8. If `<your-org>` uses SAML single sign-on, click **Configure SSO** next to the token.
9. If you did step 8, click **Authorize** next to `<your-org>`.
10. In your terminal, store the token in `GITHUB_TOKEN` without showing it. Use the line for your shell:

    ```shell
    # bash
    read -rs GITHUB_TOKEN && export GITHUB_TOKEN
    # PowerShell 7
    $env:GITHUB_TOKEN = Read-Host -MaskInput "Token"
    ```

11. Paste the token and press Enter.
12. Change to the query pack folder:

    ```shell
    cd codeql/burrow-queries
    ```

13. Publish the pack:

    ```shell
    codeql pack publish
    ```

14. Remove the token from your shell. In bash:

    ```shell
    unset GITHUB_TOKEN
    ```

    In PowerShell:

    ```shell
    Remove-Item Env:GITHUB_TOKEN
    ```

15. Go back to the root of your clone:

    ```shell
    cd ../..
    ```

16. On GitHub, go back to the **Tokens (classic)** page.
17. Next to `burrow pack publish`, click **Delete**.
18. Confirm that you want to delete the token.
19. Open the `<your-org>` organization on GitHub.
20. Click the **Packages** tab.
21. Click `<your-repo>-queries`.
22. Click **Package settings**.
23. Under "Manage Actions access", click **Add Repository**.
24. Search for this repository and select it:

    ```text
    <your-repo>
    ```

25. Set its role to **Read**.
26. Under "Danger Zone", check that the package is private. Don't click **Change visibility**.
27. In your clone, open `.github/codeql/codeql-config.yml`.
28. At the end of the file, add this `packs` block, with your pack name from `qlpack.yml`. The `python` key runs the pack in the Python job only.

    ```yaml
    packs:
      python:
        - <your-org>/<your-repo>-queries
    ```

29. Commit the change:

    ```shell
    git commit -am "Run my query pack in code scanning"
    ```

30. Push the commit:

    ```shell
    git push
    ```

31. On GitHub, wait for the CodeQL run to finish.
32. In **Code scanning**, open the "Call to deprecated cheekpouch.legacy_stash()" alert.

**You should see…**

- The `<your-repo>-queries` package (version 0.0.1) under the **Packages** tab of `<your-org>`.
- The package is private, and `<your-repo>` has **Read** access.
- After the run, a new "Call to deprecated cheekpouch.legacy_stash()" alert with rule ID `burrow/legacy-stash-call` points at the call in `booking()`.
- Your token no longer appears on the **Tokens (classic)** page.

</details>

## Lab 7: Find the pattern across repositories with variant analysis

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

A risky pattern in one repository is usually in others too. Multi-repository variant analysis runs your query from VS Code on up to 1,000 repositories and collects the results in one view. That tells you how far `legacy_stash()` has spread before you plan the fix.

1. In the upper-right corner of GitHub, select **+**, then click **New repository**.
2. Choose `<your-org>` as the owner.
3. Name the repository:

   ```text
   <your-controller-repo>
   ```

4. Select **Private**.
5. Choose to add a README file, so the repository has a commit.
6. Click **Create repository**.
7. In VS Code, click the **QL** icon in the activity bar.
8. In the "Variant Analysis Repositories" view, click **Set up controller repository**.
9. Type this and press Enter:

   ```text
   <your-org>/<your-controller-repo>
   ```

10. In the "Variant Analysis Repositories" view, click the "Add list" icon.
11. Name the list this and press Enter:

    ```text
    burrow-copies
    ```

12. Select the `burrow-copies` list.
13. Click **+**.
14. Choose **From a GitHub repository**.
15. Type the name of a Burrow copy from your facilitator's list in this form, and press Enter:

    ```text
    <your-org>/<repository>
    ```

16. Repeat steps 12 to 15 for each Burrow copy on the list.
17. Open `codeql/burrow-queries/LegacyStash.ql`.
18. Right-click in the query editor and select **CodeQL: Run Variant Analysis**.
19. Wait for the "Variant Analysis Results" view to show a result count for each repository.
20. Expand a repository to see its result.

**You should see…**

- The "Variant Analysis Results" view lists each Burrow copy.
- Copies that still call `legacy_stash()` show one result in `booking()`, and any copy that switched to `cheekpouch.lookup()` shows none.
- A repository without a CodeQL database from code scanning is listed as skipped.
- The analysis ran as a GitHub Actions workflow in your controller repository.

</details>

## Lab 8 (optional): Compiled languages and build modes

<details markdown="block">
<summary><strong>Show lab</strong></summary>

**Why it matters**

C# is a compiled language. CodeQL can read C# straight from the source code (`build-mode: none`), or it can watch a build (`autobuild` or `manual`). Default setup uses `none`: it's fast and needs no build setup, but it skips code that the build generates and may guess dependencies wrong. Running both modes on the same code shows you whether the slower build finds anything more.

This lab uses the optional C# API in `app-csharp/`. Its `Program.cs` has the same search and booking lookup bugs as Burrow, written in C#.

1. On GitHub, open `<your-repo>`.
2. Click the **Security and quality** tab.
3. In the left sidebar, click **Code scanning**.
4. Count the open alerts whose file path starts with `app-csharp/`, and note their names. There are three, in `app-csharp/Program.cs`:
   - "SQL query built from user-controlled sources" in `SearchBurrows()`.
   - "SQL query built from user-controlled sources" in `FindBooking()`.
   - "Cross-site scripting" in `SearchBurrows()`.
5. Click the **Actions** tab.
6. Open the latest run of the CodeQL workflow.
7. Note how long the C# job took.
8. In your clone, get the latest changes:

   ```shell
   git pull
   ```

9. Open the CodeQL workflow file in `.github/workflows/`.
10. In the `matrix` section, find the entry with `language: csharp`.
11. Change its `build-mode: none` to `build-mode: autobuild`.
12. Stage the file:

    ```shell
    git add .github/workflows
    ```

13. Commit it:

    ```shell
    git commit -m "Build C# for CodeQL"
    ```

14. Push it:

    ```shell
    git push
    ```

15. In the **Actions** tab, open the CodeQL run that your push started.
16. Open the C# job.
17. Wait for the job to finish, then note how long it took. The `autobuild` job takes longer, because it restores and builds the project before CodeQL analyzes it.
18. Click the **Security and quality** tab.
19. In the left sidebar, click **Code scanning**.
20. Count the open alerts whose file path starts with `app-csharp/` again. You find the same three alerts as in step 4.

**You should see…**

- The same three C# alerts in `app-csharp/Program.cs` with both build modes.
- "SQL query built from user-controlled sources" appears twice, once in `SearchBurrows()` and once in `FindBooking()`.
- "Cross-site scripting" appears once, in `SearchBurrows()`.
- The `autobuild` job takes longer than the `none` job.
- For this small API, no build is enough. On a larger codebase that generates code during its build, `autobuild` or `manual` can find more.

</details>

## Next step

[M6: Security campaign hack](../06-security-campaign-hack/README.md)

## References

- [Setting up the CodeQL CLI](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-the-command-line/set-up-codeql-cli)
- [Assessing code scanning alerts for your repository](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts)
- [Creating a new repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)
- [Running CodeQL queries](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-vs-code/running-codeql-queries)
- [Analyzing your code with CodeQL queries](https://docs.github.com/en/code-security/tutorials/customize-code-scanning/analyze-code)
- [database create](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-cli-manual/database-create)
- [database analyze](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-cli-manual/database-analyze)
- [Configuring advanced setup for code scanning](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configuring-advanced-setup-for-code-scanning)
- [Workflow configuration options for code scanning](https://docs.github.com/en/code-security/reference/code-scanning/workflow-configuration-options)
- [Repository properties for code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/repository-properties)
- [Creating and working with CodeQL packs](https://docs.github.com/en/code-security/tutorials/customize-code-scanning/create-and-work-with-codeql-packs)
- [Using the CodeQL model editor](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-vs-code/use-the-model-editor) (CodeQL model packs: public preview)
- [Editing your configuration of default setup](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/edit-default-setup) (model packs in `.github/codeql/extensions`: public preview)
- [Publishing and using CodeQL packs](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-the-command-line/publish-and-use-packs)
- [pack publish](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-cli-manual/pack-publish)
- [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [Working with the Container registry: authenticating with a personal access token (classic)](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-with-a-personal-access-token-classic)
- [About permissions for GitHub Packages](https://docs.github.com/en/packages/learn-github-packages/about-permissions-for-github-packages)
- [Configuring a package's access control and visibility](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility)
- [Running CodeQL queries at scale with multi-repository variant analysis](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-vs-code/run-queries-at-scale)
- [CodeQL code scanning for compiled languages](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/codeql-for-compiled-languages)
- [CodeQL build options and steps for compiled languages](https://docs.github.com/en/code-security/reference/code-scanning/codeql/build-options-for-compiled-languages)
- [Using API graphs in Python](https://codeql.github.com/docs/codeql-language-guides/using-api-graphs-in-python/) (codeql.github.com)
- [Metadata for CodeQL queries](https://codeql.github.com/docs/writing-codeql-queries/metadata-for-codeql-queries/) (codeql.github.com)
- [Customizing library models for Python](https://codeql.github.com/docs/codeql-language-guides/customizing-library-models-for-python/) (codeql.github.com; Python data-extension format: beta)

Last verified: YYYY-MM-DD
