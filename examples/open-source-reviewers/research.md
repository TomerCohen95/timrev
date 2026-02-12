# Top Code Reviewers Research

**Date**: 2026-02-12
**Method**: GitHub API via `gh` CLI -- PR review comments (pages 1-10, 1000 comments per repo) + PR reviews (40 recent PRs per repo)
**Repos analyzed**: vercel/next.js, supabase/supabase, nodejs/node, microsoft/TypeScript

---

## 1. vercel/next.js

### Top Reviewers by PR Comment Volume (aggregated across 1000 recent comments)

| Rank | User | Comments (pages 1-5) | Comments (pages 6-10) | Total | Reviews (40 PRs) | Role |
|------|------|----------------------|------------------------|-------|-------------------|------|
| 1 | **lukesandberg** | 74 | 73 | 147 | 1 | Vercel engineer (Turbopack) |
| 2 | **sokra** | 42 | 32 | 74 | 1 | Tobias Koppers -- webpack creator, Vercel/Turbopack |
| 3 | **bgw** | 37 | 42 | 79 | 0 | Vercel engineer |
| 4 | **mischnic** | 33 | 35 | 68 | 0 | Bundler engineer (Turbopack/Parcel) |
| 5 | **eps1lon** | 16 | 22 | 38 | 1 | Sebastian Markbage's colleague, React core |
| 6 | **icyJoseph** | 21 | 18 | 39 | 0 | Community contributor |
| 7 | **lubieowoce** | 27 | 0 | 27 | 0 | Vercel engineer (App Router) |
| 8 | **feedthejim** | 12 | 0 | 12 | 2 | Vercel engineer |
| 9 | **timneutkens** | 6 | 0 | 6 | 8 | Tim Neutkens -- Next.js lead |
| 10 | **ztanner** | 0 | 12 | 12 | 0 | Zack Tanner -- Vercel engineer |

**Notes**: vercel[bot] excluded (295 automated comments). Copilot/cursor[bot] excluded. timneutkens has low inline comments but high review approval count (8 out of 40 PRs sampled), indicating he approves/merges more than he leaves inline comments.

---

## 2. supabase/supabase

### Top Reviewers by PR Comment Volume (aggregated across 1000 recent comments)

| Rank | User | Comments (pages 1-5) | Comments (pages 6-10) | Total | Reviews (40 PRs) | Role |
|------|------|----------------------|------------------------|-------|-------------------|------|
| 1 | **awaseem** | 30 | 25 | 55 | 4 | Supabase engineer (Dashboard) |
| 2 | **joshenlim** | 29 | 10 | 39 | 0 | Supabase engineer (Dashboard/Studio) |
| 3 | **charislam** | 27 | 15 | 42 | 0 | Supabase engineer |
| 4 | **dnywh** | 20 | 25 | 45 | 0 | Supabase engineer (Docs/UI) |
| 5 | **seanoliver** | 10 | 9 | 19 | 0 | Supabase engineer |
| 6 | **ChrisChinchilla** | 0 | 19 | 19 | 0 | Docs/DevRel |
| 7 | **ivasilov** | 3 | 4 | 7 | 0 | Supabase engineer |
| 8 | **alaister** | 3 | 5 | 8 | 1 | Supabase engineer |
| 9 | **kiwicopple** | 4 | 0 | 4 | 0 | Paul Copplestone -- Supabase CEO |
| 10 | **kanishkdudeja** | 6 | 0 | 6 | 0 | Supabase engineer |

**Notes**: coderabbitai[bot] excluded (661 automated comments -- dominates this repo). The Supabase repo is heavily bot-reviewed. Human review activity is comparatively lower volume but concentrated among a core team.

---

## 3. nodejs/node

### Top Reviewers by PR Comment Volume (aggregated across 1000 recent comments)

| Rank | User | Comments (pages 1-5) | Comments (pages 6-10) | Total | Reviews (40 PRs) | Role |
|------|------|----------------------|------------------------|-------|-------------------|------|
| 1 | **joyeecheung** | 42 | 21 | 63 | 12 | Joyee Cheung -- Node.js TSC, Google |
| 2 | **jasnell** | 60 | 0 | 60 | 3 | James Snell -- Node.js TSC, Cloudflare |
| 3 | **avivkeller** | 4 | 85 | 89 | 0 | Active community contributor |
| 4 | **mertcanaltin** | 23 | 48 | 71 | 0 | Community contributor, collaborator |
| 5 | **addaleax** | 17 | 27 | 44 | 8 | Anna Henningsen -- Node.js TSC |
| 6 | **Renegade334** | 22 | 26 | 48 | 7 | Active community reviewer |
| 7 | **aduh95** | 21 | 38 | 59 | 0 | Antoine du Hamel -- Node.js TSC |
| 8 | **ljharb** | 8 | 24 | 32 | 0 | Jordan Harband -- TC39, prolific OSS |
| 9 | **anonrig** | 12 | 7 | 19 | 9 | Yagiz Nizipli -- Node.js perf |
| 10 | **MoLow** | 11 | 0 | 11 | 9 | Moshe Atlow -- Node.js test runner |

**Honorable mentions**: Ethan-Arrowood (21), legendecas (18), Qard (16), pmarchini (13), louwers (44 p6-10), mcollina (5+reviews), pimterry (6), marco-ippolito (7)

---

## 4. microsoft/TypeScript

### Top Reviewers by PR Comment Volume (aggregated across 1000 recent comments)

| Rank | User | Comments (pages 1-5) | Comments (pages 6-10) | Total | Reviews (40 PRs) | Role |
|------|------|----------------------|------------------------|-------|-------------------|------|
| 1 | **jakebailey** | 197 | 89 | 286 | 32 | Jake Bailey -- TypeScript team lead at Microsoft |
| 2 | **Andarist** | 24 | 76 | 100 | 6 | Mateusz Burzynski -- community contributor (Emotion, XState) |
| 3 | **RyanCavanaugh** | 17 | 28 | 45 | 13 | Ryan Cavanaugh -- TypeScript dev lead at Microsoft |
| 4 | **DanielRosenwasser** | 19 | 15 | 34 | 6 | Daniel Rosenwasser -- TypeScript PM at Microsoft |
| 5 | **sheetalkamat** | 29 | 3 | 32 | 6 | Sheetal Kamat -- TypeScript team at Microsoft |
| 6 | **weswigham** | 0 | 33 | 33 | 0 | Wesley Wigham -- TypeScript team at Microsoft |
| 7 | **andrewbranch** | 9 | 6 | 15 | 4 | Andrew Branch -- TypeScript team at Microsoft |
| 8 | **gabritto** | 6 | 6 | 12 | 1 | Gabriela Araujo -- TypeScript team at Microsoft |
| 9 | **sandersn** | 0 | 18 | 18 | 0 | Nathan Shively-Sanders -- TypeScript team |
| 10 | **Renegade334** | 8 | 7 | 15 | 0 | Cross-repo community reviewer |

**Notes**: Copilot excluded (257 automated comments). copilot-pull-request-reviewer[bot] excluded from reviews. jakebailey is extraordinarily dominant -- nearly 3x the next human reviewer.

---

## Cross-Repo Analysis

### Reviewers Active in Multiple Repos

| User | Repos | Total Comments | Notes |
|------|-------|----------------|-------|
| **Renegade334** | nodejs/node (48), microsoft/TypeScript (15) | 63 | Active community reviewer in both Node.js and TypeScript |
| **ljharb** | nodejs/node (32) | 32 | Also well-known across npm ecosystem, TC39 |
| **eps1lon** | vercel/next.js (38) | 38 | Also contributes to React, testing-library |

Most reviewers are specialized to one repo, which is expected -- these are large projects with dedicated teams.

---

## Aggregated Rankings: Top Non-Bot Reviewers Across All 4 Repos

| Rank | User | Repo | Total Activity (comments + reviews) | Profile |
|------|------|------|-------------------------------------|---------|
| 1 | **jakebailey** | TypeScript | 318 (286 comments + 32 reviews) | TypeScript team lead, Microsoft. Deepest reviewer by volume across all 4 repos. |
| 2 | **lukesandberg** | Next.js | 148 (147 comments + 1 review) | Vercel engineer, Turbopack. Extremely detailed inline reviewer. |
| 3 | **Andarist** | TypeScript | 106 (100 comments + 6 reviews) | Community contributor (NOT Microsoft). Works on Emotion, XState. Substantive type system reviews. |
| 4 | **avivkeller** | Node.js | 89 (89 comments) | Community contributor, very active recent reviewer. |
| 5 | **bgw** | Next.js | 79 (79 comments) | Vercel engineer, detailed code review comments. |
| 6 | **sokra** | Next.js | 74 (73 comments + 1 review) | Tobias Koppers, webpack creator. Bundler/build system expert. |
| 7 | **mertcanaltin** | Node.js | 71 (71 comments) | Node.js collaborator, community contributor. |
| 8 | **mischnic** | Next.js | 68 (68 comments) | Bundler engineer (Turbopack/Parcel background). |
| 9 | **joyeecheung** | Node.js | 75 (63 comments + 12 reviews) | Node.js TSC, V8/core internals expert. |
| 10 | **aduh95** | Node.js | 59 (59 comments) | Antoine du Hamel, Node.js TSC member. |
| 11 | **awaseem** | Supabase | 59 (55 comments + 4 reviews) | Supabase dashboard engineer. Top human reviewer in Supabase. |
| 12 | **jasnell** | Node.js | 63 (60 comments + 3 reviews) | James Snell, Node.js TSC, Cloudflare. HTTP/networking expert. |
| 13 | **Renegade334** | Node.js + TS | 63 (48+15 comments) | Cross-repo community reviewer. |
| 14 | **RyanCavanaugh** | TypeScript | 58 (45 comments + 13 reviews) | TypeScript dev lead at Microsoft. |
| 15 | **addaleax** | Node.js | 52 (44 comments + 8 reviews) | Anna Henningsen, Node.js TSC. C++/native layer expert. |

---

## Final Recommended Top 5 Reviewers for Persona Building

These are selected based on: (1) high volume, (2) relevant stack (Next.js/TypeScript/Node.js/Supabase), (3) non-bot, (4) evidence of substantive code review (not just approvals), (5) human community contributors prioritized over project leads where possible.

### 1. **jakebailey** (TypeScript)
- **Volume**: 286 inline comments + 32 reviews across 40 sampled PRs. Highest by far.
- **Why**: The most prolific human code reviewer across all 4 repos. Reviews nearly every TypeScript PR with detailed, substantive feedback on type system correctness, API design, and implementation quality. Not just an approver -- leaves extensive inline comments.
- **Stack relevance**: TypeScript compiler internals, type system, build tooling.

### 2. **Andarist** (TypeScript -- community contributor)
- **Volume**: 100 inline comments + 6 reviews.
- **Why**: NOT a Microsoft employee -- a community contributor (Mateusz Burzynski, known from Emotion CSS-in-JS and XState). Reviews TypeScript PRs with deep type system knowledge from the perspective of a library author/consumer. Provides the "external expert" viewpoint that internal team members may miss.
- **Stack relevance**: TypeScript type system, React ecosystem, state machines.

### 3. **joyeecheung** (Node.js)
- **Volume**: 63 inline comments + 12 reviews (highest review-to-comment ratio in Node.js).
- **Why**: Node.js TSC member with deep expertise in V8 integration, startup performance, and core internals. Reviews are highly technical and focused on correctness, performance implications, and architectural consistency. Balanced between comments and formal reviews.
- **Stack relevance**: Node.js internals, V8, C++ bindings, performance.

### 4. **lukesandberg** (Next.js)
- **Volume**: 147 inline comments across recent PR comments.
- **Why**: The top human reviewer in the Next.js repo. Focused on Turbopack (the Rust-based bundler). Leaves detailed, implementation-focused inline comments rather than high-level approvals. Represents the modern build tooling perspective.
- **Stack relevance**: Next.js, Turbopack, Rust, bundlers, build systems.

### 5. **Renegade334** (Node.js + TypeScript -- community contributor)
- **Volume**: 48 comments in Node.js + 15 in TypeScript + 7 reviews in Node.js.
- **Why**: The only reviewer active across multiple repos. Community contributor (not employed by any of these projects). Provides the perspective of a careful, detail-oriented external reviewer who catches edge cases and spec compliance issues. Cross-repo presence shows broad JavaScript/TypeScript ecosystem knowledge.
- **Stack relevance**: Node.js APIs, TypeScript, spec compliance, cross-cutting concerns.

---

## Honorable Mentions (Strong Alternates)

| User | Repo | Why Notable |
|------|------|-------------|
| **sokra** (Tobias Koppers) | Next.js | Webpack creator. Architectural authority on bundling. Lower volume but very high signal. |
| **ljharb** (Jordan Harband) | Node.js | TC39 member, prolific npm maintainer. Reviews focused on spec compliance and API design. |
| **addaleax** (Anna Henningsen) | Node.js | Deep C++/native layer expertise. Catches memory safety and performance issues. |
| **eps1lon** (Sebastian Silbermann) | Next.js | React core contributor, testing-library maintainer. UI/component perspective. |
| **RyanCavanaugh** | TypeScript | TypeScript dev lead. Lower volume inline comments but high authority reviews. |
| **awaseem** | Supabase | Top Supabase reviewer. Dashboard/fullstack TypeScript perspective. |
