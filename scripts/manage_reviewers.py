#!/usr/bin/env python3
"""
Manage PR reviewers via GitHub API.

Usage:
    # Add a reviewer
    ./manage_reviewers.py add ROCm/TheRock 2544 amd-shiraz

    # Remove a reviewer
    ./manage_reviewers.py remove ROCm/TheRock 2544 stellaraccident

    # List current reviewers
    ./manage_reviewers.py list ROCm/TheRock 2544

    # Assign default reviewer to all PRs without reviewers
    ./manage_reviewers.py assign-unassigned ROCm/TheRock amd-shiraz

    # Dry run
    ./manage_reviewers.py assign-unassigned ROCm/TheRock amd-shiraz --dry-run
"""

import argparse
import json
import subprocess
import sys


def run_gh(args: list[str], check: bool = True) -> tuple[bool, str]:
    """Run a gh cli command and return (success, output)."""
    cmd = ["gh"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    if check and result.returncode != 0:
        return False, result.stderr
    return True, result.stdout.strip()


def add_reviewer(repo: str, pr_number: int, username: str) -> bool:
    """Add a reviewer to a PR."""
    success, output = run_gh([
        "api", f"repos/{repo}/pulls/{pr_number}/requested_reviewers",
        "-f", f"reviewers[]={username}",
        "--method", "POST"
    ], check=False)

    if success:
        print(f"Added @{username} as reviewer to {repo}#{pr_number}")
    else:
        print(f"Failed to add reviewer: {output}", file=sys.stderr)

    return success


def remove_reviewer(repo: str, pr_number: int, username: str) -> bool:
    """Remove a reviewer from a PR."""
    success, output = run_gh([
        "api", f"repos/{repo}/pulls/{pr_number}/requested_reviewers",
        "-f", f"reviewers[]={username}",
        "--method", "DELETE"
    ], check=False)

    if success:
        print(f"Removed @{username} from {repo}#{pr_number}")
    else:
        print(f"Failed to remove reviewer: {output}", file=sys.stderr)

    return success


def list_reviewers(repo: str, pr_number: int) -> None:
    """List current reviewers for a PR."""
    success, output = run_gh([
        "api", f"repos/{repo}/pulls/{pr_number}",
        "--jq", ".requested_reviewers[].login"
    ])

    if success and output:
        reviewers = output.split("\n")
        print(f"Requested reviewers for {repo}#{pr_number}:")
        for r in reviewers:
            print(f"  - @{r}")
    else:
        print(f"No reviewers requested for {repo}#{pr_number}")

    # Also show who has reviewed
    success, output = run_gh([
        "api", f"repos/{repo}/pulls/{pr_number}/reviews",
        "--jq", "[.[] | {user: .user.login, state: .state}] | unique_by(.user)"
    ])

    if success and output:
        try:
            reviews = json.loads(output)
            if reviews:
                print(f"\nReviews submitted:")
                for r in reviews:
                    print(f"  - @{r['user']}: {r['state']}")
        except json.JSONDecodeError:
            pass


def get_prs_without_reviewers(repo: str) -> list[dict]:
    """Get PRs that have no reviewers assigned."""
    success, output = run_gh([
        "pr", "list",
        "--repo", repo,
        "--state", "open",
        "--json", "number,title,author,reviewRequests,isDraft",
        "--limit", "100"
    ])

    if not success:
        return []

    try:
        prs = json.loads(output)
        # Filter to PRs with no reviewers and not drafts
        return [pr for pr in prs
                if not pr.get("reviewRequests") and not pr.get("isDraft")]
    except json.JSONDecodeError:
        return []


def assign_unassigned(repo: str, username: str, dry_run: bool = False) -> None:
    """Assign a reviewer to all PRs without reviewers."""
    prs = get_prs_without_reviewers(repo)

    if not prs:
        print(f"No PRs without reviewers in {repo}")
        return

    print(f"Found {len(prs)} PRs without reviewers in {repo}:\n")

    for pr in prs:
        print(f"  #{pr['number']}: {pr['title'][:50]}... (by @{pr['author']['login']})")

        if dry_run:
            print(f"    Would assign @{username}")
        else:
            success = add_reviewer(repo, pr["number"], username)
            status = "assigned" if success else "FAILED"
            print(f"    -> {status}")


def main():
    parser = argparse.ArgumentParser(
        description="Manage PR reviewers via GitHub API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add reviewer
    add_parser = subparsers.add_parser("add", help="Add a reviewer to a PR")
    add_parser.add_argument("repo", help="Repository (e.g., ROCm/TheRock)")
    add_parser.add_argument("pr", type=int, help="PR number")
    add_parser.add_argument("username", help="GitHub username to add")

    # Remove reviewer
    remove_parser = subparsers.add_parser("remove", help="Remove a reviewer from a PR")
    remove_parser.add_argument("repo", help="Repository (e.g., ROCm/TheRock)")
    remove_parser.add_argument("pr", type=int, help="PR number")
    remove_parser.add_argument("username", help="GitHub username to remove")

    # List reviewers
    list_parser = subparsers.add_parser("list", help="List reviewers for a PR")
    list_parser.add_argument("repo", help="Repository (e.g., ROCm/TheRock)")
    list_parser.add_argument("pr", type=int, help="PR number")

    # Assign unassigned
    assign_parser = subparsers.add_parser("assign-unassigned",
                                          help="Assign reviewer to all PRs without reviewers")
    assign_parser.add_argument("repo", help="Repository (e.g., ROCm/TheRock)")
    assign_parser.add_argument("username", help="GitHub username to assign")
    assign_parser.add_argument("--dry-run", "-n", action="store_true",
                               help="Show what would be done without doing it")

    args = parser.parse_args()

    if args.command == "add":
        add_reviewer(args.repo, args.pr, args.username)
    elif args.command == "remove":
        remove_reviewer(args.repo, args.pr, args.username)
    elif args.command == "list":
        list_reviewers(args.repo, args.pr)
    elif args.command == "assign-unassigned":
        assign_unassigned(args.repo, args.username, args.dry_run)


if __name__ == "__main__":
    main()
