# timrev

> Build AI code reviewer personas from your team's real GitHub PR history — then review any PR as your team would.

**timrev** analyzes your team's actual code review comments to build detailed AI personas. When you review a PR, each persona independently reviews the code in that person's voice, style, and area of expertise — then delivers a consolidated team review in seconds.

**Works with**: [Claude Code](https://docs.anthropic.com/en/docs/claude-code) · [Codex](https://openai.com/index/codex/) · [Copilot CLI](https://docs.github.com/en/copilot)

---

## Why timrev?

- 🎯 **Real opinions, not generic lint** — each reviewer persona is built from hundreds of real PR comments, not boilerplate rules
- 🧑‍🤝‍🧑 **Your actual team** — get feedback from "Alice" who always catches missing error handling, and "Bob" who questions every new dependency
- ⚡ **Independent reviews** — each persona reviews in parallel, in a separate context, so they can't influence each other
- 📄 **Markdown output** — consolidated review file with blocking issues, suggestions, and a cross-reviewer summary

---

## Prerequisites

- **GitHub CLI** (`gh`) — [Install](https://cli.github.com/)
- **Python 3.8+**
- **One of**: Claude Code, Codex, or Copilot CLI

---

## Part 1: Setup

### 1. Clone and install

```bash
git clone https://github.com/TomerCohen95/timrev.git
cd timrev
./install.sh
```

This installs the two skills (`team-review` and `build-team-personas`) into your AI tool's global skills directory.

### 2. Configure your team

Edit `config/team.txt` — add one team member per line (GitHub username or display name):

```
octocat
alice-smith
Bob Jones
```

Edit `config/repos.txt` — add the repos to scan for their review history:

```
myorg/backend-api
myorg/frontend-app
myorg/shared-libs
```

> **Tip**: The more repos you add, the richer the personas. Start with repos where your team actively reviews PRs.

### 3. Authenticate

```bash
gh auth login
```

### 4. Build personas

Open your AI coding tool and say:

```
Build reviewer personas for my team
```

The tool will:
1. Show you the repos to scan and ask to confirm
2. Collect each member's review comments via the GitHub API
3. Analyze their patterns and generate a persona file in `personas/`

---

## Part 2: Review a PR

In your AI coding tool, say:

```
Review this PR: https://github.com/myorg/backend-api/pull/42
```

The tool will:
1. **Fetch** the PR details and diff from GitHub
2. **Ask** which team members should review (or "all")
3. **Ask** how deep the review should be (Quick scan / Standard / Deep dive)
4. **Ask** if there's anything specific to focus on
5. **Run** each reviewer as an independent sub-agent
6. **Save** the consolidated review to `reviews/backend-api-42.md`

### Example output

```
✅ Review saved to: reviews/backend-api-42.md
```

The review file contains:
- Each reviewer's independent analysis (blocking issues, suggestions, positive feedback)
- A consolidated summary highlighting:
  - Issues flagged by multiple reviewers (high confidence)
  - Unique catches by individual reviewers (their specialty)

---

## How It Works

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│ GitHub PRs   │────▶│  collect.py  │────▶│ personas/*.md   │
│ (real reviews)│     │ (GitHub API) │     │ (AI personas)   │
└─────────────┘     └──────────────┘     └────────┬────────┘
                                                   │
                    ┌──────────────┐                │
                    │  PR to review │                ▼
                    │  (any repo)   │──────▶ ┌──────────────┐
                    └──────────────┘        │  Sub-agents   │
                                           │  (parallel,   │
                                           │  independent) │
                                           └──────┬───────┘
                                                  │
                                                  ▼
                                         reviews/*.md
                                       (team feedback)
```

1. **Build phase**: `collect.py` scrapes each team member's review comments from GitHub. A persona file is generated capturing their priorities, principles, communication style, and domain expertise.

2. **Review phase**: When you request a review, each persona runs as an independent sub-agent reviewing the PR diff. They can't see each other's output. Results are assembled into a single markdown file with a consolidated summary.

---

## Project Structure

```
timrev/
├── collect.py                      # GitHub review comment collector
├── install.sh                      # Installs skills globally
├── config/
│   ├── team.txt                    # Team member names/usernames
│   └── repos.txt                   # GitHub repos to scan (owner/repo)
├── personas/                       # Generated persona files
├── data/                           # Raw comment JSON (gitignored)
├── repos/                          # Cloned repos (gitignored)
├── reviews/                        # Review output files (gitignored)
├── examples/
│   └── open-source-reviewers/      # Use top OSS reviewers as personas
├── templates/                      # Skill templates (source of truth)
│   ├── team-review/SKILL.md
│   └── build-team-personas/SKILL.md
├── .claude/skills/                 # Claude Code + Copilot CLI (repo-local)
│   ├── team-review/SKILL.md
│   └── build-team-personas/SKILL.md
└── .agents/skills/                 # Codex (repo-local)
    ├── team-review/SKILL.md
    └── build-team-personas/SKILL.md
```

---

## Solo Developers: Use Open Source Reviewers

Don't have a team? You can build personas from **top open source reviewers** instead — people who review PRs on Next.js, TypeScript, Node.js, and Supabase every day.

See [`examples/open-source-reviewers/`](examples/open-source-reviewers/) for:
- Pre-researched top 5 reviewers across 4 major repos
- Example `team.txt` and `repos.txt` configs
- Research methodology for finding top reviewers in any repo
- Tips for naming and using open source personas

---

## Contributing

Contributions are welcome! Please open an issue or PR.

## License

[MIT](LICENSE)
