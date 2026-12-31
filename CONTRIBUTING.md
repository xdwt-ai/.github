# Contributing to `xdwt-ai`

Thank you for contributing to Xingdongweitu AI open-source projects! Every contribution follows a lightweight, auditable workflow so history stays clean and easy to review.

> **中文摘要**：1 个 Issue = 1 个白名单分支 = 1 个 Squash Merge PR（目标 `main`）；所有提交必须包含 DCO `Signed-off-by`（`git commit -s`）；涉及公共架构/API/协议/存储格式的重大变更须先提交 RFC（`docs/rfcs/`）。

---

## 1. Strict Fork-First Workflow & Branch Naming

Every contribution — from **both external community contributors and organization maintainers** — is submitted via a **personal fork**, keeping `xdwt-ai/*` upstream repositories clean with only `main` and `release/*` branches.

```bash
# 1. Fork the target repository (e.g. xdwt-ai/rena) to your personal account
# 2. Clone your fork and add upstream
git clone https://github.com/<your-user>/rena.git
cd rena
git remote add upstream https://github.com/xdwt-ai/rena.git
git fetch upstream main

# 3. Create a topic branch from upstream/main
git checkout -b fix/<topic>-<issue> upstream/main

# 4. Commit with DCO sign-off and push ONLY to your fork
git commit -s -m "fix(scope): concise summary (#<issue>)"
git push -u origin fix/<topic>-<issue>
# 5. Open a cross-repository PR against xdwt-ai/rena:main referencing Closes #<issue>
```

Every pull request must reference an open issue (`Closes #<issue>`). Branch patterns:

| Type | Pattern | Example |
| --- | --- | --- |
| Default | `main` | Protected; PR-only |
| Delivery | `<feat\|fix\|chore\|docs\|refactor>/<kebab-topic>-<issueId>` | `feat/sparql-hints-42` |
| Hotfix | `hotfix/<kebab-topic>-<issueId>` | `hotfix/parser-panic-108` |
| Release maintenance | `release/<major>.<minor>` | `release/0.13` |
| Exploration | `exp/<kebab-topic>-<issueId>` | `exp/vector-index-99` |

Validation regex (enforced on same-repository branches; **strongly recommended but non-blocking for external fork PRs**, while Conventional PR titles, DCO `Signed-off-by`, and secret scanning remain mandatory for every PR):

```regex
^(feat|fix|chore|docs|refactor|hotfix|exp)/[a-z0-9]+(?:-[a-z0-9]+)*-[1-9][0-9]*$
```

## 2. Commit Format & Pull Requests

- **One PR = One atomic Squash commit** onto `main`. Direct pushes, force pushes, and branch deletions on `main` are blocked.
- **Conventional Commit title with issue reference**:
  `<type>(<scope>): <imperative summary> (#<issue>)`
  Example: `fix(sparql): reject malformed base direction tag (#42)`
- Keep PRs focused and include concrete verification evidence (commands run and test output summary).
- Review threads must be resolved before merge. Source branches are deleted automatically upon merge.

## 3. Developer Certificate of Origin (DCO)

Contributions are licensed under **Apache-2.0** (unless a repository states otherwise). Every commit must carry a `Signed-off-by` trailer affirming you have the right to submit the work under DCO 1.1:

```bash
git commit -s -m "fix(core): handle empty graph lookup (#42)"
```

## 4. RFC Process (`docs/rfcs/`)

Small bug fixes, docs improvements, and scoped refactors can go straight to a PR. For **significant changes**—public APIs, wire/storage formats, query semantics, or cross-module architecture—please open an **RFC Proposal** issue first and submit a markdown RFC under `docs/rfcs/` for design discussion before opening large implementation PRs.

## 5. Pre-PR Quality Checklist

- [ ] `cargo fmt --all -- --check` passes (for Rust repositories)
- [ ] `cargo clippy --all-targets -- -D warnings` passes with zero warnings
- [ ] Relevant unit/integration tests pass and evidence is summarized in the PR
- [ ] No tokens, credentials, private URLs, personal machine paths, or unrelated files are included
- [ ] All commits include `Signed-off-by` (DCO)

## 6. Release Tags

Official releases use annotated tags matching `v<major>.<minor>.<patch>` (e.g., `v0.13.0`). Lightweight tags and tag overwrites are prohibited.
