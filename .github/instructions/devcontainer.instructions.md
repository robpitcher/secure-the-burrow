---
applyTo: ".devcontainer/**"
---

# Workshop dev container

The dev container gives learners Python 3.12, the CodeQL CLI and the CodeQL extension for VS Code. It must build on both x64 (`amd64`) and `arm64` Docker hosts, including Codespaces and Apple silicon Macs.

## CodeQL bundle
- The Dockerfile picks the bundle with `dpkg --print-architecture`: `amd64` uses `codeql-bundle-linux64.tar.gz` and `arm64` uses `codeql-bundle-linux-arm64.tar.gz`. Keep both architectures working.
- Every download is checked against a pinned SHA-256. Never remove the check or download a bundle without a checksum.
- When you change `CODEQL_VERSION`, update both `CODEQL_SHA256_AMD64` and `CODEQL_SHA256_ARM64` in the same change. Take each value from the asset's `digest` on the matching `codeql-bundle-v<version>` release in `github/codeql-action`.
- `modules/05-codeql-deep-dive/README.md` names the CodeQL version in the dev container. Update it when the version changes. `modules/05-codeql-deep-dive/facilitator.md` records the version that proved the M5 answer key; change it only after rechecking those results.
- Keep the final `python --version` and `codeql version` steps, so a wrong bundle fails the image build.

## Docs
- If supported host architectures change, update `README.md` and `docs/org-setup-checklist.md`, which state that local dev containers run on x64 or arm64 Docker hosts.
