# timrev

This project builds AI code reviewer personas from real GitHub PR review history and uses them to conduct team code reviews.

## Skills

- **team-review**: Review a GitHub PR using the team's personas. Say "Review this PR: <url>".
- **build-team-personas**: Build reviewer personas from GitHub PR history. Say "Build reviewer personas for my team".

## Project Layout

- `collect.py` — Python script that collects review comments via GitHub API
- `config/team.txt` — Team member names/usernames (one per line)
- `config/repos.txt` — GitHub repos to scan (owner/repo format)
- `personas/` — Generated persona markdown files
- `data/` — Raw comment JSON data
- `reviews/` — Generated review output files
- `templates/` — Skill template files (source of truth for global install)

## Auth

Authentication uses `gh auth token` (GitHub CLI). Run `gh auth login` to authenticate.
