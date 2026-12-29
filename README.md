# Secure the Burrow

> [!WARNING]
> Burrow is intentionally vulnerable. It's sample code for GitHub's security tools to scan. Don't run it or deploy it. No lab needs it running.

Instructor-led GitHub Advanced Security workshops for developers, security teams and engineering leaders.

## Get started

[Use this template](https://github.com/robpitcher/secure-the-burrow/generate) to bring the labs into your sandbox org, then work through the modules below.

## Modules

**Status:** All seven modules are written. 🚧 marks a module that hasn't had its first dry run yet, so some steps or GitHub UI labels may not match.

| Guide | Duration | Who it's for | Status |
| --- | --- | --- | --- |
| [M1: Secret Protection](modules/01-secret-protection/README.md) | 60 min | AppSec, repository admins, developers | |
| [M2: Code Security](modules/02-code-security/README.md) | 60 min | Developers, tech leads, AppSec | |
| [M3: Supply chain](modules/03-supply-chain/README.md) | 60 min | Developers, DevOps, AppSec | |
| [M4: Rollout at scale](modules/04-rollout-at-scale/README.md) | 90 min | Organization owners, security managers, platform teams | |
| [M5: CodeQL deep dive 🚧](modules/05-codeql-deep-dive/README.md) | -- | AppSec engineers, security champions, senior developers | 🚧 Not yet tested |
| [M6: Security campaign hack 🚧](modules/06-security-campaign-hack/README.md) | -- | Developer squads and AppSec champions | 🚧 Not yet tested |
| [M7: Security posture review 🚧](modules/07-security-posture-review/README.md) | -- | AppSec leaders, engineering managers | 🚧 Not yet tested |

New to GitHub security features? Warm up with the [Secure Code Game](https://github.com/skills/secure-code-game), season 1 or 2.


## Meet Burrow

*Burrow: cozy stays for small, fluffy travelers.* Hamster hosts list their burrows. Guests search for a place to stay, book it and leave a review. Sir Nibbles prefers the Tube Maze Penthouse.

The code looks like a working booking site so that alerts have realistic context, but it refuses to start as an app. Learners scan it, read it and fix it on GitHub.

## Set up your environment

Most labs happen on GitHub. Some also need a terminal.

[Open a codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository) on your copy of the template. The dev container (`.devcontainer/devcontainer.json`) installs Python 3.12, the CodeQL CLI and the CodeQL extension for VS Code. If Codespaces is unavailable, open a local clone in VS Code with Dev Containers on an x64 or arm64 Docker host, such as an Apple silicon Mac.

To check the environment, run `python --version` and expect Python 3.12.x. Then run `codeql version` and expect the CodeQL CLI version and installation path.

You don't need to install `app/requirements.txt`. Its packages are outdated on purpose, so that Dependabot has something to report.

### For maintainers: run the tests

The tests in `app/tests/` call Burrow's code directly, without starting a server. They still run vulnerable code and install outdated packages, so run them only in a codespace or another disposable environment. From `app/`, in a virtual environment with `requirements.txt` installed, run:

```bash
python -m unittest tests/test_burrow.py
```
