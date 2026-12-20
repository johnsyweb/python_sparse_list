---
status: accepted
---

# Renovate for dependency updates (replacing Dependabot)

This is a small pure-Python library with no lockfile, so none of the aube machinery used by the Node projects applies. Dependabot's weekly grouped PRs relied on a hand-rolled auto-merge workflow. We want the fleet's behaviour: hosted Renovate, seven-day cooling, and automerge only when CI is green.

## Decision

1. **Mend Renovate (hosted)** owns pip, GitHub Actions and mise updates via [johnsyweb/renovate-config](https://github.com/johnsyweb/renovate-config).
2. **No aube-lock workflow** — there is no `aube-lock.yaml` to regenerate, so there is no `renovate-verify` check for this repository.
3. **Merge gate** — the `require-ci-clean-build` ruleset, managed in [johnsyweb/github-infra](https://github.com/johnsyweb/github-infra), requires the `ci` job. `ci` aggregates the Python version matrix, whose job names change whenever `ci/python_versions.json` does. Without a required check, GitHub would merge an auto-merge PR immediately.
4. **Python versions stay with the existing workflow** — `update-python-versions` tracks the supported versions from the Python release cycle, so Renovate ignores the `python` tool in `mise.toml`.
5. **Renovate membership** is declared in github-infra.
6. **Atomic cutover** — `.github/dependabot.yml` and `dependabot-auto-merge.yml` are removed in the same change as Renovate lands.
7. **Cooling** — Renovate `minimumReleaseAge: 7 days`.
8. **Commits** — Conventional Commits `chore(deps): …`.

## Considered options

**Keep Dependabot (rejected)** — it does not share the fleet's cooling and automerge behaviour.

**Require every matrix job by name (rejected)** — names such as `build (3.15)` change monthly, which would leave the ruleset requiring checks that never run.

## Consequences

- Add this repository to github-infra `renovate/repos.yaml` and `renovate/rulesets.yaml` (checks: `ci`).
- Open Dependabot PRs are closed after cutover; Renovate becomes the sole updater.
- `requirements.txt` entries are unpinned, so Renovate has nothing to bump there; `docs/requirements.txt` ranges are updated as they were before.
