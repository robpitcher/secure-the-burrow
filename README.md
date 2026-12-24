# Secure the Burrow

> [!WARNING]
> Burrow is intentionally vulnerable. Run it only on your own computer or in a codespace. Never deploy it or expose its port to a network.

Instructor-led GitHub Advanced Security workshops for developers, security teams and engineering leaders.

> [!TIP]
> **Start here:** Read the guides on the [workshop site](https://robpitcher.github.io/secure-the-burrow/). To do the labs, [use this template](https://github.com/robpitcher/secure-the-burrow/generate) to create your own copy, then follow [Get started](#get-started).

**Status:** All seven modules are written. 🚧 marks a module that hasn't had its first dry run yet, so some steps or GitHub UI labels may not match.

## Modules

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

## Get started

1. On the [template repository](https://github.com/robpitcher/secure-the-burrow), select **Use this template**. For details, see [Creating a repository from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).
2. Select **Create a new repository**.
3. Create a private copy in your workshop organization.
4. [Open a codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository) on **your copy**.
5. In the terminal, run:

   ```bash
   python --version
   ```

   Expect Python 3.12.x.
6. Run:

   ```bash
   codeql version
   ```

   Expect the CodeQL CLI version and installation path.

The dev container (`.devcontainer/devcontainer.json`) also installs the CodeQL extension for VS Code. If Codespaces is unavailable, open a local clone in VS Code with Dev Containers on an x64 Docker host.

## Run Burrow

You need Python 3.12. From the repository root, run:

```
python app/dev.py
```

The first run creates `app/.venv` and installs `app/requirements.txt` with pip, using your configured package index. Every run then starts Burrow at `http://127.0.0.1:5000`. In a codespace, open the forwarded port. In the GitHub Copilot app, use the **Run Burrow** script instead.

Try these:

1. Search for `Clover Hollow`, then open the burrow.
2. Pick dates on the calendar and select **Reserve**.
3. Make a Hamster Passport when checkout asks for one, then select **Pay with SeedPay**.
4. Open **Trips** and look up `NEST-07`, a finished stay that's waiting for a review, or `TUBE-18`, an upcoming stay.
5. Open **Host**, pick **Pip** and add a photo to the gallery.

SeedPay is fictional. Use made-up information only. Bookings, reviews and photos stay in `app/instance/` between runs. To reset Burrow, stop it and delete that folder.

### Optional C# API

[`app-csharp/`](app-csharp/README.md) is a small ASP.NET Core version of Burrow's search and booking lookup. Only the optional build-mode lab in [M5: CodeQL deep dive](modules/05-codeql-deep-dive/README.md) uses it. The dev container includes the .NET 10 SDK for it, and the Python labs don't need it.
