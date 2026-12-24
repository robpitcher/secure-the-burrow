# M5: CodeQL deep dive: facilitator notes

[Learner guide](README.md) | [Workshop facilitator guide](../../docs/facilitator-guide.md)

## Timing

<details markdown="block">
<summary><strong>Show section</strong></summary>

**Duration:** -- (not confirmed until the first dry run). The segment minutes below are estimates, not counting lunch and breaks.

Before the session:

- Check that learners can create private repositories and private packages in `<your-org>`, and that the org doesn't block classic personal access tokens. If they can't, use the [demo-mode shortcuts](#demo-mode-shortcuts) for Labs 6 and 7.
- Pick at least three Burrow copies in `<your-org>` that have run CodeQL code scanning, and share the list for Lab 7.
- Ask learners who work outside the dev container to download the CodeQL bundle before the day.
  - It's a large download.
  - The dev container and codespaces already include it.

| Segment | Minutes | Checkpoint |
| --- | ---: | --- |
| Introduction and setup check | 15 | `codeql version` works, the VS Code CodeQL extension is signed in, every learner has a clone of `<your-repo>`, and the `legacy_stash()` alert from M2: Code Security is open. |
| Lab 1: CLI database | 35 | `burrow.csv` has six lines, or five with the Lab 3 fix in M2: Code Security.<br>Each line matches an open alert on GitHub. |
| Lab 2: Advanced setup | 30 | The CodeQL workflow is on the default branch, and its Python and C# jobs pass. |
| Lab 3: Config file | 40 | Learners have counted alerts with and without the query filter, and can name the config line that closed each alert. |
| Lab 4: Custom query | 55 | The query finds the `booking()` call, and the query pack is pushed. |
| Lab 5: Model pack | 55 | `with-model.csv` has one more line than `no-model.csv`, and the new alert is open on GitHub. |
| Lab 6: Publish the query pack | 40 | The pack is published and private, the token is deleted, and the custom alert is open. |
| Lab 7: Variant analysis | 35 | The results view lists every Burrow copy on the list. |
| Lab 8 (optional): Build modes | 30 | Learners have counted the C# alerts and the C# job time with `none` and with `autobuild`.<br>If you skip it, give the time to Labs 4 and 5. |
| Debrief | 25 | Learners can say when to use `paths-ignore`, a custom query and a model pack. |

</details>

## Talk track

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Code scanning runs the same CodeQL engine as the CLI. If Lab 1's CSV matches GitHub, learners can trust local runs to test changes before they reach a workflow.
- **Databases.**
  - A database is a snapshot of the code.
  - Python needs no build.
  - C# can be analyzed with or without one, and Lab 8 compares the two.
- **Default and advanced setup.**
  - Default setup needs no file and picks the settings for you.
  - Advanced setup is a workflow you own.
  - Use `github/codeql-action/*@v4`: v3 is scheduled for deprecation in December 2026 ([changelog](https://github.blog/changelog/2025-10-28-upcoming-deprecation-of-codeql-action-v3/)).
- **Config files.**
  - A config file hides findings from everyone, before triage.
  - A dismissal is one alert with a reason.
  - Ask "who reviews a `paths-ignore` line?" The answer is whoever reviews the pull request, so treat config changes like code.
  - Default setup can use a config file too, through the `github-codeql-config-file` repository property.
- Measure suite choices. security-extended adds no Python alerts for Burrow, so the extra queries cost run time and buy nothing here. That's a result, not a failure.
- **The `legacy_stash()` arc.**
  - M2: Code Security shows the vendor alert.
  - Lab 3 ignores `app/vendor` and the alert disappears, but `/bookings/<code>` is still injectable.
  - Lab 4 flags every call.
  - Lab 5 brings the data-flow alert back at the call site.
  - Lab 6 runs the query on every scan.
  - Lab 7 finds the call in other repositories.
- **Custom query or model pack.**
  - A custom query says "this call is banned", whatever the input.
  - A model pack says "this argument is a SQL sink", so the standard query flags it only when user input reaches it.
  - Lab 6 shows both alerts on the same line.
- **Preview and beta features.**
  - CodeQL model packs are in public preview.
  - The Python data-extension format is in beta.
  - The model editor is in beta.
  - Expect labels and formats to change.
- **The publish token.**
  - Use the link in Lab 6 to preselect `write:packages` without `repo`. Check the scopes before generating the token, choose the shortest expiry and delete the token right after publishing.
  - The lab uses a personal access token (classic). The CodeQL CLI also accepts a GitHub App token, and a workflow can use `GITHUB_TOKEN` to publish a package associated with its repository.
- **Variant analysis.**
  - It runs as an Actions workflow in the controller repository, so it uses Actions minutes.
  - It only sees repositories that have a CodeQL database from code scanning.

</details>

## Answer key

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Counts are Python alerts.
- Subtract one from every count if the learner merged the Lab 3 fix for `photos()` in M2: Code Security.
- Line numbers are from the template and shift if a learner edits `views.py`.
- Confirm the counts in the dry run, because they can change between CodeQL releases.

| Lab | Expected alerts or results | How to confirm |
| --- | --- | --- |
| 1 | Six lines in `burrow.csv`: the five [M2: Code Security alerts](../02-code-security/facilitator.md#answer-key) in `app/burrow/views.py` (lines 38, 46, 86, 200 and 272), plus `py/sql-injection` in `legacy_stash()` at `app/vendor/cheekpouch/__init__.py` line 20.<br>Its path starts at the `code` parameter of `booking()` (`views.py` line 149). | Count the CSV lines and compare them with the M2: Code Security answer key. |
| 2 | A CodeQL workflow, usually `.github/workflows/codeql.yml`, on the default branch.<br>Its matrix has `python` and `csharp`, both with `build-mode: none`.<br>Every action is `@v4`, and `permissions` includes `packages: read`.<br>Both jobs pass, and the six Python alerts are unchanged. | Open the run in the **Actions** tab, then the alert list in **Code scanning**. |
| 3 | First push: four open alerts.<br>The `legacy_stash()` alert closes because `app/vendor` is ignored.<br>"Reflected server-side cross-site scripting" closes because of the filter.<br>After the filter is removed: five open alerts, with the cross-site scripting alert open again.<br>security-extended adds no Python alerts.<br>`/bookings/<code>` has no alert, because CodeQL no longer sees inside `cheekpouch`. | Compare open counts, then filter with `is:closed`. |
| 4 | One result: the whole `cheekpouch.legacy_stash(db, code.upper())` call in `booking()`, `app/burrow/views.py` line 153, columns 16 to 56.<br>Nothing in `app/vendor/`.<br>`cheekpouch.lookup()` isn't flagged.<br>The query finds the same call whether `app/vendor` is analyzed or ignored. | Run the query in VS Code, or with the CLI to `legacy-stash.csv`. |
| 5 | `no-model.csv` has five lines and `with-model.csv` has six.<br>The new line is `py/sql-injection` ("SQL query built from user-controlled sources") at `code.upper()` on `views.py` line 153, columns 44 to 55.<br>Its source is the `code` parameter of `booking()` on line 149.<br>On GitHub, the same alert opens after the push (six open alerts), and there's still no alert in `app/vendor/`. | Compare the two CSV files.<br>**Show paths** on GitHub goes from the `code` route parameter to the `legacy_stash()` call, ending at its `code.upper()` argument.<br>Open `/bookings/X' OR '1'='1` to show the injection. |
| 6 | Package `<your-repo>-queries`, version 0.0.1, under the `<your-org>` **Packages** tab.<br>It's private, and `<your-repo>` has **Read** access.<br>A new alert "Call to deprecated cheekpouch.legacy_stash()", rule ID `burrow/legacy-stash-call`, severity warning, security severity 7.5 (high), on `views.py` line 153.<br>Seven open Python alerts.<br>The token is deleted. | Open the package settings, the new alert and the **Tokens (classic)** page. |
| 7 | One result in `booking()` (`views.py` line 153) for each Burrow copy that still calls `legacy_stash()`, and none for a copy that switched to `lookup()`.<br>Copies without a Python CodeQL database are skipped.<br>The analysis ran as a workflow in the controller repository. | The "Variant Analysis Results" view, and the **Actions** tab of the controller repository. |
| 8 | Three open C# alerts in `app-csharp/Program.cs` with both `none` and `autobuild`, all high: `cs/sql-injection` ("SQL query built from user-controlled sources", 8.8) in `SearchBurrows()` (line 26) and `FindBooking()` (line 51), and `cs/web/xss` ("Cross-site scripting", 7.8) in `SearchBurrows()` (line 39).<br>security-extended adds no C# alerts.<br>The `autobuild` job takes longer.<br>See [Lab 8 build modes](#lab-8-build-modes). | Compare the `app-csharp/` alerts and the C# job times before and after the push. |

### The legacy_stash() story

`booking()` passes the `<code>` route parameter to `cheekpouch.legacy_stash(db, code.upper())`, and `legacy_stash()` builds SQL with an f-string. `cheekpouch.lookup()` is the parameterized replacement.

| Point in the workshop | What CodeQL sees | Open Python alerts | With the M2: Code Security fix |
| --- | --- | ---: | ---: |
| M2: Code Security, Lab 1, then Labs 1 and 2 in this module | `app/vendor` is analyzed, so the alert is in `legacy_stash()` (vendor line 20). | 6 | 5 |
| Lab 3, first push | `app/vendor` is ignored and `py/reflective-xss` is filtered.<br>No alert for the booking lookup. | 4 | 3 |
| Lab 3, filter removed | `app/vendor` is still ignored. | 5 | 4 |
| Lab 4 | The custom query flags the call locally.<br>It doesn't run on GitHub yet. | 5 | 4 |
| Lab 5 | The model pack brings `py/sql-injection` back at the call in `booking()` (`views.py` line 153). | 6 | 5 |
| Lab 6 | The published query adds `burrow/legacy-stash-call` on the same line. | 7 | 6 |

### Local proof

Proved with CodeQL CLI 2.27.7 (`codeql/python-queries` 1.9.2, `codeql/python-all` 7.2.11), with the repository root as source root and the default code scanning suite:

| Database | Default suite | With the model pack | security-extended |
| --- | ---: | ---: | ---: |
| `app/vendor` analyzed (11 Python files) | 6 | 7 | 6 |
| `paths-ignore: app/vendor` (9 Python files) | 5 | 6 | 5 |
| Lab 3 config with the filter | 4 | 5 | |

- The model pack adds the `booking()` alert in both configurations. With `app/vendor` analyzed, it sits next to the vendor alert.
- The learner flow for Lab 5 was replayed in a scratch clone: five lines, then six.
- The custom query finds one result on both databases, and `codeql pack create` accepts the query pack.
- The CLI also parses Lab 6's per-language `packs` map: a key for a language that isn't analyzed is ignored.
- Publishing, the GitHub runs and variant analysis can't be proved locally. Check them in the dry run.

The proof commands, with your own paths:

```shell
codeql database create <db-full> --language=python --source-root=<repo>
codeql database create <db-ignore> --language=python --source-root=<repo> --codescanning-config=<config-with-paths-ignore>
codeql database analyze <db-ignore> codeql/python-queries:codeql-suites/python-code-scanning.qls --format=sarif-latest --output=<base.sarif> --rerun
codeql database analyze <db-ignore> codeql/python-queries:codeql-suites/python-code-scanning.qls --format=sarif-latest --output=<model.sarif> --rerun --model-packs=<your-org>/burrow-models --additional-packs=<repo>/.github/codeql/extensions
codeql resolve extensions --model-packs=<your-org>/burrow-models --additional-packs=<repo>/.github/codeql/extensions codeql/python-queries:codeql-suites/python-code-scanning.qls
codeql database analyze <db-ignore> <repo>/codeql/burrow-queries/LegacyStash.ql --format=csv --output=<custom.csv> --rerun
codeql pack create --output=<pack-out> <repo>/codeql/burrow-queries
```

### Lab 3 solution

`.github/codeql/codeql-config.yml` for the first push. Learners delete the `query-filters` block in step 15.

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

### Lab 4 solution

`codeql/burrow-queries/qlpack.yml`:

```yaml
name: <your-org>/<your-repo>-queries
version: 0.0.1
dependencies:
  codeql/python-all: "*"
```

`codeql/burrow-queries/LegacyStash.ql`:

```ql
/**
 * @name Call to deprecated cheekpouch.legacy_stash()
 * @description legacy_stash() builds SQL from the confirmation code without
 *              parameters. Use cheekpouch.lookup() instead.
 * @kind problem
 * @problem.severity warning
 * @security-severity 7.5
 * @precision high
 * @id burrow/legacy-stash-call
 * @tags security
 *       external/cwe/cwe-089
 */

import python
import semmle.python.ApiGraphs

from API::CallNode call
where call = API::moduleImport("vendor").getMember("cheekpouch").getMember("legacy_stash").getACall()
select call, "Call to deprecated cheekpouch.legacy_stash(). Use cheekpouch.lookup() instead."
```

`API::moduleImport("vendor.cheekpouch")` finds nothing, because module names can't contain dots.

### Lab 5 solution

`.github/codeql/extensions/burrow-models/codeql-pack.yml`:

```yaml
name: <your-org>/burrow-models
version: 0.0.1
library: true
extensionTargets:
  codeql/python-all: '*'
dataExtensions:
  - models/**/*.yml
```

`.github/codeql/extensions/burrow-models/models/cheekpouch.model.yml`:

```yaml
extensions:
  - addsTo:
      pack: codeql/python-all
      extensible: sinkModel
    data:
      - ["vendor", "Member[cheekpouch].Member[legacy_stash].Argument[1,code:]", "sql-injection"]
```

- `Argument[1]` also works.
- `Argument[code:]` on its own finds nothing, because `booking()` passes `code` by position.
- `Argument[0]` is `db`.
- Code scanning uses model packs in `.github/codeql/extensions` in both default and advanced setup.

### Lab 6 solution

`.github/codeql/codeql-config.yml` after the lab:

```yaml
name: Burrow CodeQL config

paths-ignore:
  - app/vendor

queries:
  - uses: security-extended

packs:
  python:
    - <your-org>/<your-repo>-queries
```

The docs say to list packs in the config file, keyed by language, when a workflow analyzes more than one language. The C# job ignores the `python` key.

### Lab 8 build modes

The matrix entry after the lab:

```yaml
          - language: csharp
            build-mode: autobuild
```

Local proof with CodeQL CLI 2.27.7 and the default code scanning suite, with `app-csharp/` as source root. It was run on a shared machine, so the times are rough.

| Build mode | C# alerts | Lines of code scanned | Database creation | Analysis |
| --- | ---: | ---: | ---: | ---: |
| `none` | 3 | 83 | about 76 to 120 s | about 93 s |
| `autobuild` | 3 | 96 | about 166 s | about 165 s |

- Both modes report the same rules, lines and sources.
- `autobuild` runs `dotnet restore` and `dotnet build`, and it also scans four files the compiler generates under `obj/`. That explains the 13 extra lines of code, and it matches the docs: with no build, generated code isn't analyzed.
- security-extended adds no C# alerts in either mode.

Talking points:

- Default setup uses `none` for C#. It works without any build setup, which makes it the right start for most repositories.
- Use `autobuild` or `manual` when a repository generates code during its build, or when no-build results look incomplete. Compare the alert lists before switching, as in this lab.
- **The API's routes use lambdas on purpose.**
  - When the handlers were passed to `MapGet` by method name, `none` mode missed the request input and found no alerts.
  - That was only tested in `none` mode.
  - It's a good example of why it's worth checking no-build results against a build.

</details>

## Common snags

<details markdown="block">
<summary><strong>Show section</strong></summary>

| Symptom | Likely cause | Recovery |
| --- | --- | --- |
| `codeql` isn't recognized. | The bundle's `codeql` folder isn't on `PATH`. | Add it to `PATH` and open a new terminal. |
| `database create` says the folder already exists. | The learner is rerunning a step. | Add `--overwrite`. |
| Lab 1 has five lines. | The learner merged the Lab 3 fix in M2: Code Security, or `app/vendor/__init__.py` is missing in `<your-repo>`. | Check which alert is missing.<br>Without the vendor alert, check that `<your-repo>` came from the current template. |
| Counts don't change between runs. | `database analyze` reused saved results. | Add `--rerun`. |
| Learners count far more alerts in the SARIF file. | Searching for `ruleId` also counts rule definitions. | Count lines in the CSV file. |
| No **...** menu, **Switch to advanced** or **Disable CodeQL**. | The labels come from the docs and aren't confirmed. | Confirm them in the dry run.<br>Fallback: disable default setup, then click **Set up** > **Advanced** next to "CodeQL analysis". |
| The workflow editor doesn't open after **Disable CodeQL**. | Not confirmed whether it opens. | Use steps 7 and 8 of Lab 2. |
| The workflow file isn't `codeql.yml`, or the workflow is named "CodeQL Advanced". | The file and workflow name aren't confirmed. | Use the file the editor created. Note its name in the dry run. |
| The commit button reads **Commit changes** instead of **Commit new file**. | The label isn't confirmed. | Click the button that commits. Note the label in the dry run. |
| The matrix lists only `python`. | The editor didn't detect `app-csharp/`. | Labs 1 to 7 don't need C#.<br>Add the `csharp` row with `build-mode: none` before Lab 8. |
| **Code scanning** still shows the default setup configuration. | Not confirmed whether the old configuration stays listed. | Check the tool status page in the dry run.<br>Alerts from the workflow are what count. |
| The web editor proposes a new branch, or `git push` is rejected. | `burrow-merge-guard` or an org ruleset protects the default branch. | Push to a branch and merge a pull request, or set `burrow-merge-guard` to **Disabled** for this module and turn it back on in [Cleanup](#cleanup). |
| Lab 3 alerts don't close. | The run hasn't finished, or the `config-file` line isn't indented under `with:`. | Wait for the run, then check the "Initialize CodeQL" log for the config file. |
| Lab 3 closed alerts look different from fixed alerts. | Not confirmed how alerts from ignored paths and filtered queries are closed. | Note the closed reason in the dry run.<br>The count of open alerts is what matters. |
| VS Code command names differ (**CodeQL: Choose Database from Folder**, **CodeQL: Run Query on Selected Database**, **CodeQL: Run Variant Analysis**). | The extension changes its labels. | Type "CodeQL" in the Command Palette and pick the closest match.<br>Note the labels in the dry run. |
| `import semmle.python.ApiGraphs` or `python` can't be resolved. | `codeql pack install` wasn't run, or VS Code isn't open at the clone's root. | Run `codeql pack install` in `codeql/burrow-queries`, then open the clone's root folder. |
| The custom query finds nothing. | `moduleImport("vendor.cheekpouch")` was used. | Use `moduleImport("vendor").getMember("cheekpouch")`. |
| `with-model.csv` matches `no-model.csv`. | `--model-packs` is missing, the pack name doesn't match `codeql-pack.yml`, or the row uses `Argument[code:]` or `Argument[0]`. | Check the command and the row against the [Lab 5 solution](#lab-5-solution).<br>`--additional-packs` alone doesn't load a model pack. |
| `no-model.csv` already has six lines. | The database was created after the model pack was in `.github/codeql/extensions`, and the CLI loaded it on its own. | Move the `burrow-models` folder out of the clone, recreate the database with `--overwrite`, then move the folder back. |
| The model editor's labels (**Model Type**, **Input**, **Kind**, **Save all**) or its file format differ. | The model editor is in beta.<br>The docs show YAML, but it may save another format or folder name. | Note the labels in the dry run.<br>Delete the editor's folder before committing. |
| The model pack alert doesn't appear on GitHub. | The pack isn't at `.github/codeql/extensions/<pack>/codeql-pack.yml`. | Fix the path and push again. |
| `repo` is selected on the classic token form. | Selecting `write:packages` by hand also selects `repo` by default. | Don't generate the token. Reopen the link in Lab 6 step 1 and verify that `write:packages` is selected and `repo` is not. If you can't get those settings, use the facilitator's pack. |
| `Read-Host -MaskInput` fails. | Windows PowerShell 5.1 doesn't have `-MaskInput`. | Use PowerShell 7 or bash.<br>If the token shows on screen, delete it and create a new one. |
| `codeql pack publish` fails with 401 or 403. | The token isn't authorized for SSO, lacks `write:packages`, or the org limits package creation or classic tokens. | Click **Configure SSO** next to the token, or ask an org owner.<br>Fallback: use the facilitator's pack. |
| `codeql pack publish` says the version exists. | The learner is publishing again. | Raise `version` in `qlpack.yml`. |
| The pack name is rejected. | The scope or name has capital letters. | Use lowercase. |
| "Initialize CodeQL" can't download the pack. | `<your-repo>` has no **Read** access, or the workflow lacks `packages: read`. | Add the repository in **Package settings**, and add `packages: read` to `permissions`. |
| The package was made public. | A learner clicked **Change visibility**. | It can't be made private again.<br>Delete the package as in [Cleanup](#cleanup) and publish it again. |
| After Lab 6, a local `database create` with the config file fails with "Could not create access credentials". | The config file now lists the private pack. | Set `GITHUB_TOKEN` to a token with `read:packages`, or remove the `packs` block for local runs. |
| **Set up controller repository**, the "Add list" icon, **+** or **From a GitHub repository** look different. | The labels aren't confirmed. | Note them in the dry run. |
| Variant analysis won't start. | The controller repository has no commit, or it's public while the targets are private. | Add a README, and make the controller repository private. |
| Learners can't create the controller repository. | Members can't create repositories in `<your-org>`. | Use a shared controller repository that you created. |
| A Burrow copy is skipped. | It has no Python CodeQL database from code scanning. | Expected. Pick copies that have finished a CodeQL run. |
| A token was pasted into chat or a file. | It's exposed. | Delete it on the **Tokens (classic)** page at once. |
| The C# job fails with `autobuild` because the SDK doesn't support .NET 10. | The runner doesn't have the .NET 10 SDK.<br>GitHub-hosted runners include the software `autobuild` needs, but a project can require a newer SDK. | Before "Initialize CodeQL", add a step that uses `actions/setup-dotnet@v6` with `dotnet-version: '10.0.x'`.<br>Confirm in the dry run whether it's needed. |
| No C# job, or no `app-csharp/` alerts. | The matrix has no `csharp` entry, or the C# job failed. | Add the `csharp` entry with `build-mode: none`, push, and wait for it to finish before step 4 of Lab 8. |
| The C# job name differs from the docs examples. | The job name comes from the generated workflow. | Open the job that names `csharp`. Note its name in the dry run. |

</details>

## Demo-mode shortcuts

<details markdown="block">
<summary><strong>Show section</strong></summary>

- Create `burrow-db` and `burrow-db-ignore` before the session. Show the CSV files and the Lab 4 query live.
- Switch a demo copy to advanced setup and push the Lab 3 config the day before. Show the counts and the closed alerts live.
- Publish a `<your-org>/<demo-copy>-queries` pack before the session and grant **Read** to each learner's copy. Learners who can't publish skip to Lab 6 step 27 and use that pack name.
- Create the controller repository and the `burrow-copies` list before the session. Run the variant analysis live.
- Show the injection live. Run:

  ```shell
  python app/dev.py
  ```

  Then open `/bookings/X' OR '1'='1`. The first stay is returned.
- For a short CLI-only version, run Labs 1, 4 and 5 locally and skip the GitHub steps.

</details>

## Cleanup

<details markdown="block">
<summary><strong>Show section</strong></summary>

Run cleanup after the session. Each step names its scope.

1. Delete the `packs` block from `.github/codeql/codeql-config.yml`, and commit the change to the default branch (each learner copy). Do this before step 2. While the config names a deleted pack, every CodeQL run fails because it can't download the pack.
2. Delete each query pack (organization). In `<your-org>`, click the **Packages** tab, click `<your-repo>-queries`, then click **Package settings**. Under "Danger Zone", click **Delete this package**, type the package name, and click **I understand the consequences, delete this package**. You can restore a deleted package for 30 days.
3. Delete the controller repositories (organization).
4. Check that every learner deleted the `burrow pack publish` token on their **Tokens (classic)** page (each learner).
5. If you disabled `burrow-merge-guard` for this module, set it back to **Active** (each learner copy).
6. Delete the local databases and output files next to the clone: `burrow-db`, `burrow-db-ignore`, `burrow.sarif`, `burrow.csv`, `legacy-stash.csv`, `no-model.csv` and `with-model.csv` (each learner machine).
7. Optional, only if a later session needs default setup (each learner copy): delete the CodeQL workflow file and `.github/codeql/codeql-config.yml`, then enable default setup. Default setup keeps using the model pack in `.github/codeql/extensions` until you delete it. Default setup analyzes C# with `none` again, whatever Lab 8 changed.

</details>
