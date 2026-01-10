#!/usr/bin/env python3
"""
Personal PR review queue management.

Usage:
    # Show queue as table
    ./my_queue.py

    # Remove self from PRs with other active reviewers
    ./my_queue.py --prune

    # Filter by repo
    ./my_queue.py --repo TheRock

    # JSON output
    ./my_queue.py --json

    # Dry run prune (show what would be removed)
    ./my_queue.py --prune --dry-run
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from typing import Any


# Default repos to check
DEFAULT_REPOS = [
    "ROCm/TheRock",
    "ROCm/rccl",
    "ROCm/rocm-libraries",
    "ROCm/rocm-systems",
]


def run_gh(args: list[str], check: bool = True) -> str:
    """Run a gh cli command and return stdout."""
    cmd = ["gh"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    if check and result.returncode != 0:
        print(f"Error running: {' '.join(cmd)}", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        if check:
            sys.exit(1)
    return result.stdout.strip()


def get_current_user() -> str:
    """Get the current GitHub username."""
    result = run_gh(["api", "user", "--jq", ".login"])
    return result


def get_review_queue(username: str, repos: list[str]) -> list[dict[str, Any]]:
    """Get PRs awaiting review from the given user."""
    all_prs = []

    for repo in repos:
        try:
            result = run_gh([
                "pr", "list",
                "--repo", repo,
                "--search", f"review-requested:{username}",
                "--state", "open",
                "--json", "number,title,author,createdAt,updatedAt,isDraft,url",
                "--limit", "50"
            ], check=False)

            if result:
                prs = json.loads(result)
                for pr in prs:
                    pr["repo"] = repo
                    pr["repo_short"] = repo.split("/")[1]
                all_prs.extend(prs)
        except json.JSONDecodeError:
            continue

    return all_prs


def is_codeowner_review(repo: str, number: int) -> bool:
    """Check if PR review request is from CODEOWNERS (no individual reviewers, only teams)."""
    result = run_gh([
        "api", f"repos/{repo}/pulls/{number}",
        "--jq", "{individual: (.requested_reviewers | length), teams: (.requested_teams | length)}"
    ], check=False)

    if not result:
        return False

    try:
        data = json.loads(result)
        return data.get("individual", 0) == 0 and data.get("teams", 0) > 0
    except json.JSONDecodeError:
        return False


def get_pr_reviewers(repo: str, number: int) -> dict[str, Any]:
    """Get reviewer info for a specific PR."""
    result = run_gh([
        "api", f"repos/{repo}/pulls/{number}",
        "--jq", "{requested_reviewers: .requested_reviewers, reviews: []}"
    ], check=False)

    if not result:
        return {"requested_reviewers": [], "reviews": []}

    try:
        data = json.loads(result)
    except json.JSONDecodeError:
        return {"requested_reviewers": [], "reviews": []}

    # Also get reviews to see who has actually reviewed
    reviews_result = run_gh([
        "api", f"repos/{repo}/pulls/{number}/reviews",
        "--jq", "[.[] | {user: .user.login, state: .state}]"
    ], check=False)

    if reviews_result:
        try:
            data["reviews"] = json.loads(reviews_result)
        except json.JSONDecodeError:
            pass

    return data


def get_other_reviewers(repo: str, number: int, current_user: str) -> tuple[list[str], list[str]]:
    """Get other requested reviewers and people who have reviewed."""
    info = get_pr_reviewers(repo, number)

    requested = [r["login"] for r in info.get("requested_reviewers", [])
                 if r["login"] != current_user]

    reviewed = list(set(r["user"] for r in info.get("reviews", [])
                        if r["user"] != current_user))

    return requested, reviewed


def days_ago(iso_date: str) -> int:
    """Calculate days since the given ISO date."""
    dt = datetime.fromisoformat(iso_date.replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    return (now - dt).days


def remove_self_as_reviewer(repo: str, number: int, username: str, dry_run: bool = False) -> bool:
    """Remove self as reviewer from a PR."""
    if dry_run:
        print(f"  Would remove {username} from {repo}#{number}")
        return True

    result = subprocess.run([
        "gh", "api",
        f"repos/{repo}/pulls/{number}/requested_reviewers",
        "-f", f"reviewers[]={username}",
        "--method", "DELETE"
    ], capture_output=True, text=True)

    return result.returncode == 0


def format_table(prs: list[dict], current_user: str, show_other_reviewers: bool = True) -> str:
    """Format PRs as a simple text table (for non-JSON output)."""
    if not prs:
        return "No PRs in queue."

    lines = []
    for pr in prs:
        repo_short = pr.get("repo_short", pr.get("repo", ""))
        number = pr["number"]
        url = pr.get("url", f"https://github.com/{pr['repo']}/pull/{number}")
        title = pr["title"]
        author = pr["author"]["login"]
        age = days_ago(pr["createdAt"])

        lines.append(f"{repo_short}#{number}: {title}")
        lines.append(f"  URL: {url}")
        lines.append(f"  Author: @{author} | Age: {age}d")

        if show_other_reviewers:
            requested = pr.get("_other_requested", [])
            reviewed = pr.get("_other_reviewed", [])
            if requested or reviewed:
                others = []
                if reviewed:
                    others.append(f"reviewed: {', '.join(reviewed)}")
                if requested:
                    others.append(f"pending: {', '.join(requested)}")
                lines.append(f"  Other reviewers: {'; '.join(others)}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Personal PR review queue management",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--repo", "-r", help="Filter to specific repo (e.g., TheRock)")
    parser.add_argument("--prune", "-p", action="store_true",
                        help="Remove self from PRs with other active reviewers")
    parser.add_argument("--dry-run", "-n", action="store_true",
                        help="Show what would be pruned without doing it")
    parser.add_argument("--json", "-j", dest="json_output", action="store_true",
                        help="Output as JSON")
    parser.add_argument("--user", "-u", help="GitHub username (auto-detected if not provided)")

    args = parser.parse_args()

    # Get current user
    username = args.user or get_current_user()

    # Determine repos to check
    if args.repo:
        # Handle short names like "TheRock" -> "ROCm/TheRock"
        if "/" not in args.repo:
            repos = [f"ROCm/{args.repo}"]
        else:
            repos = [args.repo]
    else:
        repos = DEFAULT_REPOS

    # Get queue
    prs = get_review_queue(username, repos)

    if not prs:
        if args.json_output:
            print("[]")
        else:
            print("Queue empty!")
        return

    # Enrich with other reviewer info and codeowner detection
    for pr in prs:
        requested, reviewed = get_other_reviewers(pr["repo"], pr["number"], username)
        pr["_other_requested"] = requested
        pr["_other_reviewed"] = reviewed
        pr["_has_other_attention"] = bool(requested or reviewed)
        pr["_is_codeowner"] = is_codeowner_review(pr["repo"], pr["number"])

    # Handle prune mode
    if args.prune:
        to_prune = [pr for pr in prs if pr["_has_other_attention"]]

        if not to_prune:
            print("No PRs to prune - you're the only reviewer on all of them.")
            return

        print(f"Pruning {len(to_prune)} PRs with other reviewer attention:\n")

        for pr in to_prune:
            others = pr["_other_requested"] + pr["_other_reviewed"]
            print(f"  {pr['repo_short']}#{pr['number']}: {pr['title'][:40]}...")
            print(f"    Other reviewers: {', '.join(others)}")

            success = remove_self_as_reviewer(pr["repo"], pr["number"], username, args.dry_run)
            if not args.dry_run:
                status = "removed" if success else "FAILED"
                print(f"    -> {status}")

        # Show remaining
        remaining = [pr for pr in prs if not pr["_has_other_attention"]]
        if remaining:
            print(f"\nRemaining in queue ({len(remaining)} PRs where you're sole reviewer):")
            print(format_table(remaining, username, show_other_reviewers=False))
        else:
            print("\nQueue empty after pruning!")
        return

    # Output
    if args.json_output:
        # Clean up internal fields for JSON output
        output = []
        for pr in prs:
            clean_pr = {k: v for k, v in pr.items() if not k.startswith("_")}
            clean_pr["other_requested"] = pr.get("_other_requested", [])
            clean_pr["other_reviewed"] = pr.get("_other_reviewed", [])
            clean_pr["is_codeowner_review"] = pr.get("_is_codeowner", False)
            output.append(clean_pr)
        print(json.dumps(output, indent=2))
    else:
        print(f"Review queue for @{username} ({len(prs)} PRs):\n")
        print(format_table(prs, username))


if __name__ == "__main__":
    main()
