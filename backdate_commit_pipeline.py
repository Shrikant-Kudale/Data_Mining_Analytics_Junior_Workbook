#!/usr/bin/env python3
"""Interactive backdated Git commit pipeline for Data-Mining-Analytics-Junior-Workbook.

Walks through Day-01 (2025-07-01) to Day-31 (2025-07-31) and creates N commits per day
with sorted daytime timestamps (+05:30). Run it from the repository root.
"""
import json
import os
import random
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TZ = timezone(timedelta(hours=5, minutes=30))
CMD_TIMEOUT = 15            # seconds for every local git command
PUSH_TIMEOUT = 300          # network push may take longer
BASE_FILES = ["README.md", "mining_lab.py", "metadata.json"]
ROOT_FILES = ["README.md", "repo_metadata.json", "requirements.txt",
              ".gitignore", "backdate_commit_pipeline.py"]
REVISION_NOTES = [
    "Clarified the learning objectives and tightened the wording.",
    "Added a reminder to re-run the lab after changing the random seed.",
    "Reviewed formulas and verified notation against course notes.",
    "Added a suggestion to compare results with a library implementation.",
    "Polished the practice exercises and key takeaways.",
    "Re-read the lab output and added interpretation hints.",
]


def log(message=""):
    print(message, flush=True)


def git(*args, check=True, timeout=CMD_TIMEOUT, env=None):
    """Run a git command inside ROOT with a timeout."""
    cmd = ["git", *args]
    try:
        result = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True,
                                text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Timed out after {timeout}s: {' '.join(cmd)}")
    if check and result.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\n{result.stderr.strip()}")
    return result


def ask_int(prompt, default, low=1, high=20):
    while True:
        raw = input(f"{prompt} [{default}]: ").strip()
        if not raw:
            return default
        if raw.isdigit() and low <= int(raw) <= high:
            return int(raw)
        log(f"  Please enter a whole number between {low} and {high}.")


def setup_repository():
    lock = ROOT / ".git" / "index.lock"
    if lock.exists():
        lock.unlink()
        log("Removed stale .git/index.lock")
    if not (ROOT / ".git").exists():
        git("init")
        # 'git branch -M' can fail on an unborn branch in older git versions
        if git("branch", "-M", "main", check=False).returncode != 0:
            git("symbolic-ref", "HEAD", "refs/heads/main")
        log("Initialised a new repository on branch 'main'")
    else:
        log("Existing .git directory found")
    for key, fallback in (("user.name", "Student"), ("user.email", "student@example.com")):
        current = git("config", key, check=False).stdout.strip()
        if not current:
            value = input(f"Git {key} is not set. Enter a value [{fallback}]: ").strip() or fallback
            git("config", key, value)
            log(f"  Set {key} = {value}")


def configure_remote():
    url = input("Empty GitHub repository URL (e.g. https://github.com/you/repo.git): ").strip()
    if not url:
        log("No URL entered; skipping remote setup (push will be unavailable).")
        return False
    if git("remote", "get-url", "origin", check=False).returncode == 0:
        git("remote", "set-url", "origin", url)
    else:
        git("remote", "add", "origin", url)
    log(f"Remote 'origin' -> {url}")
    return True


def make_times(day, count, rng):
    """Return `count` sorted timestamps between 09:00 and 21:00 on `day`."""
    minutes = sorted(rng.sample(range(9 * 60, 21 * 60), count))
    return [datetime(day.year, day.month, day.day, m // 60, m % 60,
                     rng.randint(0, 59), tzinfo=TZ) for m in minutes]


def plan_stages(count):
    """List of file groups to stage per commit; an empty group means a revision commit."""
    k = min(count, len(BASE_FILES))
    stages = [BASE_FILES[i * len(BASE_FILES) // k:(i + 1) * len(BASE_FILES) // k] for i in range(k)]
    stages += [[] for _ in range(count - k)]
    return stages


def append_revision_note(readme_path, index):
    note = REVISION_NOTES[index % len(REVISION_NOTES)]
    with open(readme_path, "a", encoding="utf-8") as handle:
        handle.write(f"\n> Revision note {index + 1}: {note}\n")


def commit(message, when):
    env = os.environ.copy()
    stamp = when.isoformat()
    env["GIT_AUTHOR_DATE"] = stamp
    env["GIT_COMMITTER_DATE"] = stamp
    git("commit", "-m", message, env=env)


def main():
    log("=== Data-Mining-Analytics-Junior-Workbook: backdated commit pipeline ===")
    setup_repository()
    has_commits = git("rev-parse", "--verify", "HEAD", check=False).returncode == 0
    if has_commits:
        answer = input("This repository already has commits. Continue anyway? [y/N]: ").strip().lower()
        if answer != "y":
            log("Aborted.")
            return
    has_remote = configure_remote()
    low = ask_int("Minimum commits per day", 2)
    high = ask_int("Maximum commits per day", 5)
    if high < low:
        log(f"Maximum below minimum; using {low} for both.")
        high = low

    rng = random.Random()
    summary = []
    total = 0
    log("\nCreating commits...")
    for n in range(1, 32):
        folder = ROOT / f"Day-{n:02d}"
        meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
        day = datetime.strptime(meta["date"], "%Y-%m-%d").date()
        count = rng.randint(low, high)
        times = make_times(day, count, rng)
        stages = plan_stages(count)
        messages = meta.get("commit_messages", [])
        revisions = 0
        for i, (files, when) in enumerate(zip(stages, times)):
            if n == 1 and i == 0:
                for name in ROOT_FILES:
                    if (ROOT / name).exists():
                        git("add", name)
            if files:
                for name in files:
                    git("add", f"Day-{n:02d}/{name}")
            else:
                append_revision_note(folder / "README.md", revisions)
                revisions += 1
                git("add", f"Day-{n:02d}/README.md")
            message = messages[i] if i < len(messages) else f"{meta['topic'][:50]}: revision {i + 1}"
            commit(message, when)
            total += 1
            log(f"  Day-{n:02d} commit {i + 1}/{count} at {when.strftime('%Y-%m-%d %H:%M')} +05:30 | {message}")
        summary.append((n, meta["date"], count, times[0].strftime("%H:%M"), times[-1].strftime("%H:%M")))
        log(f"Day-{n:02d} done ({count} commits)")

    log("\n" + "-" * 52)
    log(f"{'Day':<8}{'Date':<13}{'Commits':<9}{'First':<8}{'Last':<8}")
    log("-" * 52)
    for n, d, c, first, last in summary:
        log(f"{'Day-%02d' % n:<8}{d:<13}{c:<9}{first:<8}{last:<8}")
    log("-" * 52)
    log(f"Total commits: {total}")

    if not has_remote:
        log("No remote configured; add one with 'git remote add origin <url>' and push manually.")
        return
    answer = input("Push all commits to origin main now? [y/N]: ").strip().lower()
    if answer == "y":
        try:
            subprocess.run(["git", "push", "-u", "origin", "main"], cwd=ROOT,
                           check=True, timeout=PUSH_TIMEOUT)
            log("Push complete.")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            log(f"Push failed: {exc}\nFix authentication or the remote URL, then run: git push -u origin main")
    else:
        log("Skipped push. Run 'git push -u origin main' when you are ready.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("\nInterrupted by user.")
    except RuntimeError as error:
        log(f"\nError: {error}")
