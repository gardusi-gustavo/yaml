#!/usr/bin/env python3
"""Apply the standard main-protection ruleset to every active repository.

Rulesets are an authenticated administration API. SSH cannot create, update, or
disable them. This script needs a credential with Administration: write on the
selected repositories.

Usage:

    GH_TOKEN=... python3 scripts/apply_rulesets.py --check
    GH_TOKEN=... python3 scripts/apply_rulesets.py --apply --yes
    GH_TOKEN=... python3 scripts/apply_rulesets.py --apply --yes --no-checks
    GH_TOKEN=... python3 scripts/apply_rulesets.py --apply --yes --repo cpp
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKS = ROOT / "docs" / "rulesets" / "main.json"
NO_CHECKS = ROOT / "docs" / "rulesets" / "main-no-checks.json"
CATALOG = ROOT / "docs" / "repository-descriptions.json"
NAME = "main-protection"
SKIP = {"gardusi-gustavo/private"}


def repos(only: list[str]) -> list[str]:
    if only:
        return sorted(r if "/" in r else f"gardusi-gustavo/{r}" for r in only)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    return sorted(
        f"gardusi-gustavo/{name}"
        for name in data
        if f"gardusi-gustavo/{name}" not in SKIP
    )


def gh(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], text=True, capture_output=True, timeout=120)


def has_caller(slug: str) -> bool:
    result = gh([
        "api",
        f"repos/{slug}/contents/.github/workflows/event-pull-request.yml",
        "--jq", ".name",
    ])
    return result.returncode == 0


def existing(slug: str) -> int | None:
    result = gh([
        "api", f"repos/{slug}/rulesets",
        "--jq", f'.[] | select(.name=="{NAME}") | .id',
    ])
    if result.returncode != 0 or not result.stdout.strip():
        return None
    return int(result.stdout.strip().splitlines()[0])


def apply_one(slug: str, apply: bool, no_checks: bool) -> str:
    if os.environ.get("GH_TOKEN") is None:
        return "GH_TOKEN is missing"
    source = NO_CHECKS if no_checks or not has_caller(slug) else CHECKS
    rule_id = existing(slug)
    action = "update" if rule_id else "create"
    if not apply:
        return f"would {action} from {source.name}"
    method = "PUT" if rule_id else "POST"
    path = f"repos/{slug}/rulesets/{rule_id}" if rule_id else f"repos/{slug}/rulesets"
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        handle.write(source.read_text(encoding="utf-8"))
        filename = handle.name
    try:
        result = gh(["api", "--method", method, path, "--input", filename])
    finally:
        os.unlink(filename)
    if result.returncode != 0:
        return f"failed: {result.stderr.strip()[:100]}"
    return f"{action}d"


def main() -> int:
    parser = argparse.ArgumentParser(prog="apply_rulesets.py", description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--apply", action="store_true")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--no-checks", action="store_true",
                        help="use the PR-only ruleset even when CI exists")
    parser.add_argument("--repo", action="append", default=[])
    args = parser.parse_args()

    for slug in repos(args.repo):
        try:
            print(f"{slug:40} {apply_one(slug, args.apply and args.yes, args.no_checks)}")
        except Exception as exc:
            print(f"{slug:40} error: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
