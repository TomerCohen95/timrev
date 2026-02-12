# Using timrev with Open Source Reviewers

> Get your code reviewed by AI personas trained on the world's best open source reviewers — without having a team of your own.

## The Idea

timrev is designed for teams, but **solo developers** and **small teams** can use it to build personas from top open source reviewers. Instead of analyzing your own team's PR history, you analyze the review patterns of the most prolific and respected code reviewers in the open source community.

The result: AI review personas that catch the same issues that top contributors to Next.js, TypeScript, Node.js, and Supabase would catch.

## Why This Works

- PR review comments on public repos are **public data**
- Top reviewers leave **hundreds of substantive comments** — enough to build rich personas
- Their review patterns reflect **real engineering standards** at world-class projects
- Each reviewer has **distinct expertise** — type safety, performance, bundlers, API design
- Independent sub-agent reviews mean you get **multiple expert perspectives** on every PR

## Quick Start

### 1. Choose your stack

Pick repos where your technology stack overlaps. Examples:

| Your Stack | Repos to Scan |
|---|---|
| Next.js / React | `vercel/next.js`, `facebook/react` |
| TypeScript | `microsoft/TypeScript` |
| Node.js | `nodejs/node` |
| Supabase / Postgres | `supabase/supabase` |
| Full-stack JS/TS | All of the above |

### 2. Find top reviewers

Use the GitHub API to find the most active reviewers in your target repos:

```bash
# Top reviewers by inline comment volume (last 500 comments)
for PAGE in 1 2 3 4 5; do
  gh api "repos/OWNER/REPO/pulls/comments?per_page=100&page=$PAGE" \
    --jq '[.[].user.login]'
done | jq -s 'add | group_by(.) | map({user: .[0], count: length}) | sort_by(-.count) | .[0:10]'
```

**What to look for:**
- High comment volume (50+ comments in recent history)
- Non-bot accounts (exclude `vercel[bot]`, `coderabbitai[bot]`, `copilot[bot]`, etc.)
- Substantive inline comments (not just approvals)
- Mix of project maintainers and community contributors

### 3. Configure and collect

```bash
# Copy the example configs
cp examples/open-source-reviewers/repos.txt config/repos.txt
cp examples/open-source-reviewers/team.txt config/team.txt

# Edit to your preferences, then collect
python3 collect.py
```

### 4. Build personas and review

```
# In Claude Code / Codex / Copilot CLI:
Build reviewer personas for my team

# Then:
Review this PR: https://github.com/myorg/myrepo/pull/42
```

## Pre-Researched Reviewers

The example configs in this directory include 5 top reviewers researched across `vercel/next.js`, `supabase/supabase`, `nodejs/node`, and `microsoft/TypeScript` (February 2026):

| Reviewer | Primary Repo | Expertise | Comment Volume |
|---|---|---|---|
| **jakebailey** | TypeScript | Type system, compiler internals, API design | 286 comments |
| **Andarist** | TypeScript | Type system (community perspective), React ecosystem | 100 comments |
| **joyeecheung** | Node.js | V8 internals, startup performance, core APIs | 75 comments |
| **lukesandberg** | Next.js | Turbopack, bundlers, build systems | 147 comments |
| **Renegade334** | Node.js + TypeScript | Cross-cutting concerns, spec compliance, edge cases | 63 comments |

See `research.md` in this directory for the full research methodology and data.

## Tips

- **More repos = richer personas.** A reviewer who only comments on one repo will have a narrow persona. If they're active in multiple repos, add all of them.
- **Community contributors are valuable.** They provide an "outsider" perspective that project maintainers may miss.
- **Mix specialties.** Pick reviewers with different focus areas (performance, types, security, API design) for the most diverse review coverage.
- **Update periodically.** Re-run collection every few months to capture evolving review patterns.

## Naming Personas

For open source personas, consider naming them by expertise rather than person:

| Real Reviewer | Persona Name |
|---|---|
| jakebailey | "The Type Guardian" |
| joyeecheung | "The Runtime Expert" |
| lukesandberg | "The Build System Architect" |
| Andarist | "The Library Consumer" |
| Renegade334 | "The Spec Enforcer" |

This avoids any awkwardness around using real people's names while preserving the review quality.
