#!/usr/bin/env python3

import re
import subprocess
import sys


def run_git(*args):
    return subprocess.check_output(
        ["git", *args], text=True
    ).strip()


def calculate_version():
    try:
        latest_tag = run_git(
            "describe", "--tags", "--abbrev=0"
        )
    except subprocess.CalledProcessError:
        print("Error: No version tag found.")
        sys.exit(1)

    match = re.fullmatch(
        r"v?(\d+)\.(\d+)\.(\d+)", latest_tag
    )

    if not match:
        print(f"Invalid version tag: {latest_tag}")
        sys.exit(1)

    major, minor, patch = map(int, match.groups())

    commits = run_git(
        "log", f"{latest_tag}..HEAD",
        "--pretty=format:%s%n%b"
    )

    if not commits:
        print(latest_tag)
        return

    messages = commits.splitlines()

    breaking = any(
        "BREAKING CHANGE:" in message
        or re.match(
            r"^[a-z]+(?:\([^)]*\))?!:",
            message
        )
        for message in messages
    )

    features = any(
        re.match(r"^feat(?:\([^)]*\))?:", message)
        for message in messages
    )

    fixes = any(
        re.match(r"^fix(?:\([^)]*\))?:", message)
        for message in messages
    )

    if breaking:
        major += 1
        minor = 0
        patch = 0
    elif features:
        minor += 1
        patch = 0
    elif fixes:
        patch += 1

    print(f"v{major}.{minor}.{patch}")


if __name__ == "__main__":
    calculate_version()
