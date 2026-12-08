# Commit Identity Audit

[Português (Brasil)](README.pt-BR.md)

A small, offline command-line tool that checks whether recent Git commits use a
GitHub `noreply` author address or another address that may need to be linked to
your GitHub account.

The tool never prints commit email addresses and does not make network requests.
It cannot tell whether a non-`noreply` address is verified on GitHub; it points
you to the account setting where you can check that yourself.

## Install

Requires Python 3.10 or newer and Git.

```bash
python -m pip install .
```

## Use

Run it from a repository, or pass a repository path:

```bash
commit-identity-audit
commit-identity-audit C:/src/my-project --limit 50
commit-identity-audit . --json
```

The default report shows the most recent 20 commits. `--limit` accepts a value
from 1 to 200. JSON output is also privacy-preserving: it contains commit hashes,
author names, dates, subjects, and an address category, but never the address.

## Reading the report

- **GitHub noreply format**: the author address has GitHub's `users.noreply.github.com`
  format. Confirm that the commit is attributed to the expected GitHub account.
- **Other address**: the address is not in that format. GitHub can still associate
  it with your account if it is added and verified in **Settings → Emails**.
- **No commits found**: the repository has no commits in the requested range, or
  Git could not read its history.

This is a local diagnostic, not an eligibility checker. It does not change Git
history, update Git configuration, or determine whether a third-party program
will count a commit.

## Privacy

Commit email values are read locally only to classify them. They are never
included in terminal output or JSON output. No telemetry, network access, or
repository writes are performed.

## Project note

This initial implementation was prepared with AI assistance. Review the code and
reports before relying on them; GitHub attribution rules and program eligibility
are determined by GitHub and the relevant program, not by this tool.

## License

MIT. See [LICENSE](LICENSE).
