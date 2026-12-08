"""Read and classify commit identities without exposing email addresses."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
import re
import subprocess
from pathlib import Path

_RECORD_SEPARATOR = "\x00"
_GITHUB_NOREPLY = re.compile(
    r"^(?:\d+\+[^@]+|[^@]+)@users\.noreply\.github\.com$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class CommitRecord:
    """A privacy-safe summary of a commit."""

    short_hash: str
    author: str
    date: str
    subject: str
    identity_type: str

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


class GitCommandError(RuntimeError):
    """Raised when Git is unavailable or the selected path is not a repository."""


def _run_git(args: list[str], cwd: Path) -> str:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as exc:
        raise GitCommandError("Git was not found. Install Git and try again.") from exc

    if result.returncode != 0:
        message = result.stderr.strip() or "Git could not read this repository."
        raise GitCommandError(message)
    return result.stdout


def is_github_noreply(address: str) -> bool:
    """Return whether an address uses either common GitHub noreply format."""

    return bool(_GITHUB_NOREPLY.fullmatch(address.strip()))


def read_commits(repository: Path, limit: int = 20) -> list[CommitRecord]:
    """Read recent commits and return summaries that do not contain email data."""

    if not 1 <= limit <= 200:
        raise ValueError("limit must be between 1 and 200")

    root_text = _run_git(["rev-parse", "--show-toplevel"], repository)
    root = Path(root_text.strip())
    pretty = "%x1e%H%x00%an%x00%ae%x00%aI%x00%s"
    output = _run_git(["log", f"-n{limit}", f"--format={pretty}"], root)

    records: list[CommitRecord] = []
    for raw_record in output.split("\x1e"):
        chunk = raw_record.strip().split(_RECORD_SEPARATOR)
        if len(chunk) < 5:
            continue
        commit_hash, author, email, date, subject = chunk[:5]
        if not commit_hash:
            continue
        parsed_date = datetime.fromisoformat(date.replace("Z", "+00:00"))
        records.append(
            CommitRecord(
                short_hash=commit_hash[:7],
                author=author,
                date=parsed_date.date().isoformat(),
                subject=subject,
                identity_type=(
                    "github_noreply" if is_github_noreply(email) else "other_address"
                ),
            )
        )
    return records
