#!/usr/bin/env python3
"""
Post a review comment on a GitHub PR, optionally anchored to a specific line.

Usage:
    # Top-level comment
    ./post_pr_comment.py ROCm/TheRock 2839 "Your comment here"

    # Line-anchored comment
    ./post_pr_comment.py ROCm/TheRock 2839 "Your comment" --file path/to/file.txt --line 42

    # Multi-line range comment (lines 40-42)
    ./post_pr_comment.py ROCm/TheRock 2839 "Your comment" --file path/to/file.txt --line 42 --start-line 40

    # Suggested change (wraps body in suggestion block)
    ./post_pr_comment.py ROCm/TheRock 2839 "replacement code" --file path/to/file.txt --line 42 --suggestion

    # Comment from file
    ./post_pr_comment.py ROCm/TheRock 2839 --body-file comment.md --file path/to/file.txt --line 42

    # Dry run (show what would be posted)
    ./post_pr_comment.py ROCm/TheRock 2839 "Test" --dry-run

Notes:
    - Automatically fetches the PR head commit SHA
    - Automatically appends Claude attribution line
    - Uses gh cli for authentication (must be logged in)
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


ATTRIBUTION = "\n\n---\n*Comment posted by Claude Code at reviewer's request*"


def run_gh(args: list[str], input_data: str | None = None) -> str:
    """Run a gh cli command and return stdout."""
    cmd = ["gh"] + args
    result = subprocess.run(
        cmd,
        input=input_data,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"Error running: {' '.join(cmd)}", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def get_pr_head_sha(repo: str, pr_number: int) -> str:
    """Get the head commit SHA for a PR."""
    result = run_gh([
        "api", f"repos/{repo}/pulls/{pr_number}",
        "--jq", ".head.sha"
    ])
    return result


def post_comment(
    repo: str,
    pr_number: int,
    body: str,
    file_path: str | None = None,
    line: int | None = None,
    start_line: int | None = None,
    side: str = "RIGHT",
    suggestion: bool = False,
    dry_run: bool = False,
) -> dict | None:
    """Post a review comment on a PR."""

    # Wrap in suggestion block if requested
    if suggestion:
        body = f"```suggestion\n{body}\n```"

    # Add attribution
    body = body.rstrip() + ATTRIBUTION

    # Get commit SHA
    commit_sha = get_pr_head_sha(repo, pr_number)

    if file_path and line:
        # Line-anchored comment
        comment_data = {
            "path": file_path,
            "line": line,
            "side": side,
            "body": body,
        }
        # Add start_line for multi-line comments
        if start_line is not None:
            comment_data["start_line"] = start_line
            comment_data["start_side"] = side

        review_data = {
            "event": "COMMENT",
            "commit_id": commit_sha,
            "comments": [comment_data]
        }
    else:
        # Top-level comment
        review_data = {
            "event": "COMMENT",
            "commit_id": commit_sha,
            "body": body,
        }

    if dry_run:
        print("=== DRY RUN ===")
        print(f"Repo: {repo}")
        print(f"PR: #{pr_number}")
        print(f"Commit: {commit_sha}")
        if file_path and line:
            if start_line:
                print(f"File: {file_path}:{start_line}-{line} ({side})")
            else:
                print(f"File: {file_path}:{line} ({side})")
        print(f"\n--- Comment Body ---\n{body}\n--- End Body ---")
        print(f"\n--- JSON Payload ---\n{json.dumps(review_data, indent=2)}\n--- End JSON ---")
        return None

    # Write to temp file and post
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(review_data, f)
        temp_path = f.name

    try:
        result = run_gh([
            "api", f"repos/{repo}/pulls/{pr_number}/reviews",
            "--method", "POST",
            "--input", temp_path,
        ])
        response = json.loads(result)
        print(f"Posted: {response.get('html_url', 'success')}")
        return response
    finally:
        Path(temp_path).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(
        description="Post a review comment on a GitHub PR",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("repo", help="Repository in owner/name format (e.g., ROCm/TheRock)")
    parser.add_argument("pr", type=int, help="PR number")
    parser.add_argument("body", nargs="?", help="Comment body (or use --body-file)")
    parser.add_argument("--body-file", "-f", type=Path, help="Read comment body from file")
    parser.add_argument("--file", dest="file_path", help="File path for line-anchored comment")
    parser.add_argument("--line", "-l", type=int, help="Line number for line-anchored comment (end line if using --start-line)")
    parser.add_argument("--start-line", "-s", type=int, help="Start line for multi-line range comment")
    parser.add_argument("--side", choices=["LEFT", "RIGHT"], default="RIGHT",
                        help="Side of diff: RIGHT for new code (default), LEFT for old code")
    parser.add_argument("--suggestion", "-S", action="store_true",
                        help="Wrap body in a GitHub suggestion block")
    parser.add_argument("--dry-run", "-n", action="store_true",
                        help="Show what would be posted without posting")

    args = parser.parse_args()

    # Get body from argument or file
    if args.body_file:
        body = args.body_file.read_text()
    elif args.body:
        body = args.body
    else:
        parser.error("Must provide comment body or --body-file")

    # Validate line-anchored comment args
    if (args.file_path is None) != (args.line is None):
        parser.error("--file and --line must be used together")

    # Validate start-line requires line
    if args.start_line is not None and args.line is None:
        parser.error("--start-line requires --line")

    # Validate suggestion requires file/line
    if args.suggestion and args.file_path is None:
        parser.error("--suggestion requires --file and --line")

    post_comment(
        repo=args.repo,
        pr_number=args.pr,
        body=body,
        file_path=args.file_path,
        line=args.line,
        start_line=args.start_line,
        side=args.side,
        suggestion=args.suggestion,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
