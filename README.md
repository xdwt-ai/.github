# `xdwt-ai/.github`

Organization-wide profile, community health files, issue/PR templates, CI workflow templates, and repository governance standards for **Xingdongweitu AI (`xdwt-ai`)**.

## Contents

| Path | Purpose |
| --- | --- |
| `profile/README.md` | Organization landing page shown on `https://github.com/xdwt-ai` |
| `CONTRIBUTING.md` | Branching, commits, Squash PRs, DCO (`Signed-off-by`), and RFC workflow |
| `CODE_OF_CONDUCT.md` | Contributor Covenant v2.1 |
| `SECURITY.md` | Private vulnerability reporting & coordinated disclosure |
| `SUPPORT.md` | Community vs. commercial support routing |
| `ISSUE_TEMPLATE/` | Structured YAML issue forms (`bug_report`, `feature_request`, `rfc_proposal`) |
| `PULL_REQUEST_TEMPLATE.md` | PR checklist enforcing issue linkage, verification evidence, and DCO |
| `workflow-templates/` | Reusable GitHub Actions templates (`rust-ci`, `governance-pr-check`) |
| `rulesets/` | Standard branch (`protect-main`) and release tag (`protect-release-tags`) rulesets |
| `scripts/apply-repo-governance.py` | Zero-dependency onboarding script to apply governance to any public `xdwt-ai/<repo>` |

## Onboarding a New Public Repository

> Note: Organization-level repository rulesets require GitHub Team. While `xdwt-ai` is on the Free plan, run the onboarding script below for every newly created public repository so identical rulesets, merge controls, security scanning, and orthogonal labels are enforced at the repository level.

```bash
export GITHUB_TOKEN="<your-org-admin-token>"
python3 scripts/apply-repo-governance.py <repo-name>
```
