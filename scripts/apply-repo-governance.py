#!/usr/bin/env python3
"""Apply standard xdwt-ai governance settings, rulesets, and orthogonal labels
to a public repository under the `xdwt-ai` GitHub organization.

Usage:
    export GITHUB_TOKEN="<org-admin-token>"
    python3 scripts/apply-repo-governance.py <repo-name>
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ORG = "xdwt-ai"
API = "https://api.github.com"

LABELS = [
    ("epic", "5319e7", "Multi-PR tracking issue"),
    ("requirement", "0e8a16", "Feature or requirement"),
    ("bug", "d73a4a", "Something isn't working"),
    ("tech-debt", "fbca04", "Refactoring or technical debt"),
    ("governance", "1d76db", "Repo, CI, or release governance"),
    ("spike", "c5def5", "Time-boxed investigation or PoC"),
    ("rfc", "0052cc", "Request for Comments design proposal"),
    ("P0-blocker", "b60205", "Critical release blocker"),
    ("P1-high", "d93f0b", "High priority"),
    ("P2-normal", "fef2c0", "Normal priority"),
    ("good first issue", "7057ff", "Good for newcomers"),
    ("help wanted", "008672", "Extra attention is needed"),
    ("documentation", "0075ca", "Improvements or additions to documentation"),
]


def api_req(token, method, path, payload=None, allow=()):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "xdwt-ai-repo-governance",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{API}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        if e.code in allow:
            return e.code, raw[:500]
        raise RuntimeError(f"{method} {path} -> HTTP {e.code}: {raw[:500]}") from None


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 scripts/apply-repo-governance.py <repo-name>")
    repo = sys.argv[1]
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("ERROR: GITHUB_TOKEN environment variable is required")

    root = Path(__file__).resolve().parent.parent
    ruleset_files = [
        root / "rulesets" / "public-repo-main-protection.json",
        root / "rulesets" / "public-repo-tag-protection.json",
    ]

    # 1. Squash-only merge settings & auto-delete branches
    api_req(
        token,
        "PATCH",
        f"/repos/{ORG}/{repo}",
        {
            "allow_squash_merge": True,
            "allow_merge_commit": False,
            "allow_rebase_merge": False,
            "delete_branch_on_merge": True,
            "allow_auto_merge": False,
            "squash_merge_commit_title": "PR_TITLE",
            "squash_merge_commit_message": "PR_BODY",
        },
    )
    print(f"[ok] updated merge settings on {ORG}/{repo}")

    # 2. Security scanning (best-effort on public repos)
    st, body = api_req(
        token,
        "PATCH",
        f"/repos/{ORG}/{repo}",
        {
            "security_and_analysis": {
                "secret_scanning": {"status": "enabled"},
                "secret_scanning_push_protection": {"status": "enabled"},
            }
        },
        allow=(403, 422),
    )
    print(f"[info] security_and_analysis status={st}")

    # 3. Repository rulesets (idempotent upsert by name)
    _, existing = api_req(token, "GET", f"/repos/{ORG}/{repo}/rulesets")
    by_name = {r["name"]: r["id"] for r in (existing or [])}
    for rf in ruleset_files:
        payload = json.loads(rf.read_text(encoding="utf-8"))
        name = payload["name"]
        if name in by_name:
            api_req(token, "PUT", f"/repos/{ORG}/{repo}/rulesets/{by_name[name]}", payload)
            print(f"[ok] updated ruleset '{name}' on {ORG}/{repo}")
        else:
            api_req(token, "POST", f"/repos/{ORG}/{repo}/rulesets", payload)
            print(f"[ok] created ruleset '{name}' on {ORG}/{repo}")

    # 4. Orthogonal labels (idempotent upsert)
    _, cur_labels = api_req(token, "GET", f"/repos/{ORG}/{repo}/labels?per_page=100")
    existing_labels = {l["name"] for l in (cur_labels or [])}
    for name, color, desc in LABELS:
        body = {"name": name, "color": color, "description": desc}
        if name in existing_labels:
            api_req(token, "PATCH", f"/repos/{ORG}/{repo}/labels/{name.replace(' ', '%20')}", body)
        else:
            api_req(token, "POST", f"/repos/{ORG}/{repo}/labels", body)
    print(f"[ok] synced {len(LABELS)} orthogonal labels on {ORG}/{repo}")


if __name__ == "__main__":
    main()
