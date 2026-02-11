#!/usr/bin/env python3
"""
Collect team members' PR review comments from GitHub repositories.
Reads repo list from config/repos.txt and team members from config/team.txt.
Extracts code context from local clones for inline comments.
Saves per-member JSON to ./data/
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

import requests

API_BASE = "https://api.github.com"
REPOS_DIR = "repos"
DATA_DIR = "data"
CONFIG_DIR = "config"
MAX_WORKERS = 10
MAX_RETRIES = 5


def parse_repo(entry):
    """Parse a repo entry into (owner, repo_name).

    Accepts: owner/repo
    """
    entry = entry.strip().rstrip("/")
    parts = entry.split("/")
    if len(parts) == 2:
        return parts[0], parts[1]
    raise ValueError(f"Cannot parse repo: {entry}. Expected format: owner/repo")


def get_gh_token():
    """Get GitHub token: prefer gh CLI, fall back to GITHUB_TOKEN env var."""
    try:
        result = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True, text=True, timeout=10,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    token = os.environ.get("GITHUB_TOKEN", "")
    if token:
        return token
    return None


def get_session(token):
    """Create an authenticated requests session with retry logic."""
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry

    s = requests.Session()
    s.headers.update({
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    retry = Retry(total=MAX_RETRIES, backoff_factor=1,
                  status_forcelist=[500, 502, 503, 504],
                  allowed_methods=["GET"])
    adapter = HTTPAdapter(max_retries=retry)
    s.mount("https://", adapter)
    s.mount("http://", adapter)
    return s


def api_get(session, url, params=None):
    """GET with rate-limit retry and exponential backoff."""
    for attempt in range(MAX_RETRIES):
        try:
            r = session.get(url, params=params, timeout=30)
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            wait = min(2 ** attempt, 60)
            print(f"  Connection error, retrying in {wait}s (attempt {attempt + 1}/{MAX_RETRIES}): {e}")
            time.sleep(wait)
            continue
        if r.status_code in (403, 429):
            retry_after = r.headers.get("Retry-After")
            if retry_after:
                wait = int(retry_after)
            else:
                reset = r.headers.get("X-RateLimit-Reset")
                if reset:
                    wait = max(int(reset) - int(time.time()), 1)
                else:
                    wait = min(2 ** attempt, 60)
            print(f"  Rate limited. Waiting {wait}s (attempt {attempt + 1}/{MAX_RETRIES})...")
            time.sleep(wait)
            continue
        r.raise_for_status()
        return r
    raise requests.exceptions.ConnectionError(f"Failed after {MAX_RETRIES} attempts: {url}")


def paginate(session, url, params=None):
    """Fetch all pages using Link header pagination."""
    params = dict(params or {})
    params.setdefault("per_page", 100)
    results = []
    page = 0
    while url:
        page += 1
        r = api_get(session, url, params=params)
        batch = r.json()
        results.extend(batch)
        if page % 10 == 0:
            print(f"    ...fetched {len(results)} items ({page} pages)")
        # Parse Link header for next page
        link = r.headers.get("Link", "")
        url = None
        params = None  # params are embedded in the next URL
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part.split(";")[0].strip().strip("<>")
                break
    return results


def load_config():
    """Load repos and team members from config files."""
    repos_file = os.path.join(CONFIG_DIR, "repos.txt")
    team_file = os.path.join(CONFIG_DIR, "team.txt")

    if not os.path.isfile(repos_file):
        print(f"ERROR: {repos_file} not found. Create it with one repo per line (owner/repo).")
        sys.exit(1)
    if not os.path.isfile(team_file):
        print(f"ERROR: {team_file} not found. Create it with one team member per line.")
        sys.exit(1)

    with open(repos_file) as f:
        repo_entries = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    with open(team_file) as f:
        members = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    repos = []
    for entry in repo_entries:
        owner, name = parse_repo(entry)
        repos.append({"owner": owner, "name": name, "full_name": f"{owner}/{name}"})

    return repos, members


def list_all_prs(session, repo_info):
    """List all PRs in a repo (all states), paginated."""
    url = f"{API_BASE}/repos/{repo_info['full_name']}/pulls"
    return paginate(session, url, params={"state": "all"})


def fetch_all_review_comments(session, repo_info):
    """Fetch ALL inline review comments across all PRs in the repo at once."""
    url = f"{API_BASE}/repos/{repo_info['full_name']}/pulls/comments"
    return paginate(session, url, params={"sort": "created", "direction": "desc"})


def fetch_reviews(session, repo_info, pr_number):
    """Fetch top-level reviews for a PR (verdict + body)."""
    url = f"{API_BASE}/repos/{repo_info['full_name']}/pulls/{pr_number}/reviews"
    return paginate(session, url)


def fetch_review_comments(session, repo_info, pr_number):
    """Fetch inline review comments for a PR (path, line, diff_hunk, body)."""
    url = f"{API_BASE}/repos/{repo_info['full_name']}/pulls/{pr_number}/comments"
    return paginate(session, url)


def fetch_pr(session, repo_info, pr_number):
    """Fetch a single PR's metadata."""
    url = f"{API_BASE}/repos/{repo_info['full_name']}/pulls/{pr_number}"
    return api_get(session, url).json()


def get_code_context(repo_path, commit_sha, file_path, line, context_lines=10):
    """Extract code around a specific line at a specific commit using git show."""
    if not commit_sha or not file_path or not line:
        return None
    try:
        fp = file_path.lstrip("/")
        result = subprocess.run(
            ["git", "show", f"{commit_sha}:{fp}"],
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode != 0:
            return None
        lines = result.stdout.splitlines()
        start = max(0, line - context_lines - 1)
        end = min(len(lines), line + context_lines)
        context = []
        for i in range(start, end):
            marker = ">>>" if i == line - 1 else "   "
            context.append(f"{marker} {i + 1:4d} | {lines[i]}")
        return "\n".join(context)
    except Exception:
        return None


def clone_repo(repo_info):
    """Clone a repo into ./repos/{name} if not already cloned."""
    repo_name = repo_info["name"]
    repo_path = os.path.join(REPOS_DIR, repo_name)
    if os.path.isdir(repo_path):
        print(f"  Repo {repo_name} already cloned, fetching latest...")
        subprocess.run(["git", "fetch", "--all", "-q"], cwd=repo_path, capture_output=True)
        return repo_path

    print(f"  Cloning {repo_info['full_name']}...")
    result = subprocess.run(
        ["gh", "repo", "clone", repo_info["full_name"], repo_path, "--", "--quiet"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        # Fallback to git clone with token
        token = get_gh_token()
        if token:
            clone_url = f"https://x-access-token:{token}@github.com/{repo_info['full_name']}.git"
            result = subprocess.run(
                ["git", "clone", "--quiet", clone_url, repo_path],
                capture_output=True, text=True,
            )
        if result.returncode != 0:
            print(f"  ERROR cloning {repo_name}: {result.stderr}")
            return None
    return repo_path


def matches_member(user_obj, target):
    """Check if a GitHub user object matches the target member (login or display name)."""
    if not user_obj:
        return False
    target_lower = target.lower()
    login = (user_obj.get("login") or "").lower()
    name = (user_obj.get("name") or "").lower()
    # Also check display_name if present (some API responses)
    display = (user_obj.get("display_name") or "").lower()
    return (
        target_lower in login
        or target_lower in name
        or login == target_lower
        or (display and target_lower in display)
    )


def process_pr(session, repo_info, repo_path, pr, target_member):
    """Process a single PR: fetch reviews + comments, filter by target member."""
    pr_number = pr["number"]
    head_sha = pr.get("head", {}).get("sha")

    # Fetch both review types
    reviews = fetch_reviews(session, repo_info, pr_number)
    review_comments = fetch_review_comments(session, repo_info, pr_number)

    threads = []

    # Process top-level reviews (verdict + body)
    for review in reviews:
        if not matches_member(review.get("user"), target_member):
            continue
        body = (review.get("body") or "").strip()
        if not body:
            continue
        threads.append({
            "thread_id": review.get("id"),
            "file_path": None,
            "line": None,
            "status": review.get("state"),  # APPROVED, CHANGES_REQUESTED, COMMENTED
            "code_context": None,
            "reviewer_comments": [{
                "content": body,
                "published_date": review.get("submitted_at", ""),
            }],
            "full_conversation": [{
                "author": review["user"]["login"],
                "content": body,
                "published_date": review.get("submitted_at", ""),
            }],
        })

    # Process inline review comments (file-level)
    for comment in review_comments:
        if not matches_member(comment.get("user"), target_member):
            continue
        body = (comment.get("body") or "").strip()
        if not body:
            continue

        file_path = comment.get("path")
        line = comment.get("line") or comment.get("original_line")

        code_context = None
        if file_path and line and repo_path:
            code_context = get_code_context(repo_path, head_sha, file_path, line)

        # Build conversation from the thread (in_reply_to_id chain)
        conversation = [{
            "author": comment["user"]["login"],
            "content": body,
            "published_date": comment.get("created_at", ""),
        }]

        threads.append({
            "thread_id": comment.get("id"),
            "file_path": file_path,
            "line": line,
            "status": None,
            "code_context": code_context,
            "reviewer_comments": [{
                "content": body,
                "published_date": comment.get("created_at", ""),
            }],
            "full_conversation": conversation,
        })

    if not threads:
        return None

    return {
        "pr_id": pr_number,
        "title": pr.get("title", ""),
        "description": (pr.get("body") or "")[:500],
        "status": pr.get("state", ""),
        "author": pr.get("user", {}).get("login", ""),
        "created_date": pr.get("created_at", ""),
        "url": pr.get("html_url", ""),
        "source_branch": pr.get("head", {}).get("ref", ""),
        "target_branch": pr.get("base", {}).get("ref", ""),
        "threads": threads,
    }


def process_repo(repo_info, target_member):
    """Full pipeline for a single repo and single team member.

    Uses the repo-level review comments endpoint to fetch all comments at once,
    filters by the target member, then fetches PR metadata and top-level reviews
    only for PRs where the member left comments. This avoids fetching all PRs
    individually which is prohibitively slow for large repos.
    """
    repo_name = repo_info["name"]
    print(f"\n{'=' * 60}")
    print(f"Processing: {repo_info['full_name']} (reviewer: {target_member})")
    print(f"{'=' * 60}")

    repo_path = clone_repo(repo_info)

    token = get_gh_token()
    if not token:
        print("  ERROR: Not authenticated. Run 'gh auth login' or set GITHUB_TOKEN.")
        return []
    session = get_session(token)

    # Fetch all inline review comments for the repo at once
    print(f"  Fetching all review comments for repo...")
    all_comments = fetch_all_review_comments(session, repo_info)
    print(f"  Found {len(all_comments)} total review comments")

    # Filter comments by target member and group by PR number
    member_comments_by_pr = {}
    for comment in all_comments:
        if not matches_member(comment.get("user"), target_member):
            continue
        # Extract PR number from pull_request_url
        pr_url = comment.get("pull_request_url", "")
        pr_number = int(pr_url.rstrip("/").split("/")[-1]) if pr_url else None
        if pr_number:
            member_comments_by_pr.setdefault(pr_number, []).append(comment)

    pr_numbers = sorted(member_comments_by_pr.keys())
    print(f"  {target_member} commented on {len(pr_numbers)} PRs")

    if not pr_numbers:
        return []

    # Fetch PR metadata and top-level reviews only for relevant PRs
    results = []
    completed = 0

    def _process_pr(pr_number):
        pr = fetch_pr(session, repo_info, pr_number)
        head_sha = pr.get("head", {}).get("sha")
        inline_comments = member_comments_by_pr[pr_number]

        threads = []

        # Fetch and process top-level reviews (verdict + body)
        reviews = fetch_reviews(session, repo_info, pr_number)
        for review in reviews:
            if not matches_member(review.get("user"), target_member):
                continue
            body = (review.get("body") or "").strip()
            if not body:
                continue
            threads.append({
                "thread_id": review.get("id"),
                "file_path": None,
                "line": None,
                "status": review.get("state"),
                "code_context": None,
                "reviewer_comments": [{
                    "content": body,
                    "published_date": review.get("submitted_at", ""),
                }],
                "full_conversation": [{
                    "author": review["user"]["login"],
                    "content": body,
                    "published_date": review.get("submitted_at", ""),
                }],
            })

        # Process inline comments (already fetched)
        for comment in inline_comments:
            body = (comment.get("body") or "").strip()
            if not body:
                continue
            file_path = comment.get("path")
            line = comment.get("line") or comment.get("original_line")
            code_context = None
            if file_path and line and repo_path:
                code_context = get_code_context(repo_path, head_sha, file_path, line)
            threads.append({
                "thread_id": comment.get("id"),
                "file_path": file_path,
                "line": line,
                "status": None,
                "code_context": code_context,
                "reviewer_comments": [{
                    "content": body,
                    "published_date": comment.get("created_at", ""),
                }],
                "full_conversation": [{
                    "author": comment["user"]["login"],
                    "content": body,
                    "published_date": comment.get("created_at", ""),
                }],
            })

        if not threads:
            return None

        return {
            "pr_id": pr_number,
            "title": pr.get("title", ""),
            "description": (pr.get("body") or "")[:500],
            "status": pr.get("state", ""),
            "author": pr.get("user", {}).get("login", ""),
            "created_date": pr.get("created_at", ""),
            "url": pr.get("html_url", ""),
            "source_branch": pr.get("head", {}).get("ref", ""),
            "target_branch": pr.get("base", {}).get("ref", ""),
            "threads": threads,
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(_process_pr, pr_num): pr_num for pr_num in pr_numbers}
        for future in as_completed(futures):
            completed += 1
            if completed % 50 == 0 or completed == len(pr_numbers):
                print(f"  Progress: {completed}/{len(pr_numbers)} PRs checked")
            try:
                result = future.result()
                if result:
                    results.append(result)
            except Exception as e:
                pr_num = futures[future]
                print(f"  ERROR on PR #{pr_num}: {e}")

    results.sort(key=lambda x: x.get("created_date", ""), reverse=True)
    return results


def safe_filename(name):
    """Convert a display name or username to a safe filename slug."""
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def main():
    parser = argparse.ArgumentParser(description="Collect team PR review comments from GitHub")
    parser.add_argument("--member", help="Collect for a single team member (username or display name)")
    args = parser.parse_args()

    token = get_gh_token()
    if not token:
        print("ERROR: Not authenticated. Run 'gh auth login' or set GITHUB_TOKEN.")
        sys.exit(1)

    repos, members = load_config()
    print(f"Loaded {len(repos)} repos and {len(members)} team members")

    if args.member:
        match = [m for m in members if args.member.lower() in m.lower()]
        if not match:
            print(f"ERROR: No member matching '{args.member}' in config/team.txt")
            sys.exit(1)
        members = match
        print(f"Filtering to member(s): {members}")

    os.makedirs(REPOS_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)

    for member in members:
        member_slug = safe_filename(member)
        print(f"\n{'#' * 60}")
        print(f"# Collecting reviews for: {member}")
        print(f"{'#' * 60}")

        all_results = {}
        for repo_info in repos:
            try:
                all_results[repo_info["name"]] = process_repo(repo_info, member)
            except Exception as e:
                print(f"  FAILED: {repo_info['full_name']}: {e}")
                all_results[repo_info["name"]] = []

        # Save consolidated per-member file
        consolidated = []
        for repo_name, results in all_results.items():
            for r in results:
                r["repo"] = repo_name
                consolidated.append(r)
        consolidated.sort(key=lambda x: x.get("created_date", ""), reverse=True)

        output_path = os.path.join(DATA_DIR, f"{member_slug}_comments.json")
        with open(output_path, "w") as f:
            json.dump(consolidated, f, indent=2)

        total_prs = len(consolidated)
        total_comments = sum(
            len(t["reviewer_comments"])
            for r in consolidated
            for t in r["threads"]
        )
        print(f"\n  ✅ {member}: {total_prs} PRs with {total_comments} review comments")
        print(f"  Saved to {output_path}")

    print(f"\n{'=' * 60}")
    print("COLLECTION COMPLETE")
    print(f"{'=' * 60}")
    for member in members:
        member_slug = safe_filename(member)
        path = os.path.join(DATA_DIR, f"{member_slug}_comments.json")
        if os.path.isfile(path):
            with open(path) as f:
                data = json.load(f)
            n_comments = sum(len(t["reviewer_comments"]) for r in data for t in r["threads"])
            print(f"  {member}: {len(data)} PRs, {n_comments} comments → {path}")


if __name__ == "__main__":
    main()
