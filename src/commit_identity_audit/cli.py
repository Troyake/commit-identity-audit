"""Command-line interface for Commit Identity Audit."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .core import GitCommandError, read_commits


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="commit-identity-audit",
        description="Check recent Git commit identity formats without showing emails.",
    )
    parser.add_argument(
        "repository",
        nargs="?",
        type=Path,
        default=Path.cwd(),
        help="repository path (defaults to the current directory)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="number of recent commits to inspect (1–200; default: 20)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print a privacy-safe JSON report",
    )
    return parser


def _print_text(records: list[dict[str, str]]) -> None:
    if not records:
        print("No commits found.")
        return

    print(f"Checked {len(records)} recent commit(s). Email addresses are hidden.\n")
    for record in records:
        label = (
            "GitHub noreply format"
            if record["identity_type"] == "github_noreply"
            else "Other address"
        )
        print(
            f"{record['date']}  {record['short_hash']}  {label}  "
            f"{record['author']} — {record['subject']}"
        )

    other_count = sum(item["identity_type"] == "other_address" for item in records)
    if other_count:
        print(
            "\nFor commits marked Other address, check whether the author address "
            "is linked to your GitHub account in Settings → Emails."
        )


def main() -> int:
    args = _parser().parse_args()
    try:
        commits = read_commits(args.repository, args.limit)
    except (GitCommandError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    records = [commit.to_dict() for commit in commits]
    if args.json:
        print(json.dumps(records, indent=2, ensure_ascii=False))
    else:
        _print_text(records)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
