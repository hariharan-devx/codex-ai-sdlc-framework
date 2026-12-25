"""Git-aware local checks. Never print matched content."""
from pathlib import Path
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def git(*args, allowed=(0,)):
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True)
    if result.returncode not in allowed:
        raise ValueError(f"Git {args[0]} failed. Check repository state.")
    return result.stdout


def paths(*args):
    return [os.fsdecode(p) for p in git("ls-files", "-z", *args).split(b"\0") if p]


def sensitive(name):
    p = Path(name)
    return (p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.example")
            or p.suffix.lower() in {".pem", ".key", ".p12", ".pfx"})


def check_git():
    issues = []
    branch = git("symbolic-ref", "--quiet", "--short", "HEAD", allowed=(0, 1)).decode().strip()
    protected = {"main", "master", "production", "release"}
    protected.update(n.strip() for n in os.getenv("SDLC_PROTECTED_BRANCHES", "").split(","))
    if not branch or branch in protected or branch.startswith("release/"):
        issues.append("Detached HEAD or protected branch. Use an isolated topic branch.")
    if paths("--unmerged"):
        issues.append("Unmerged paths require resolution.")
    for name in paths("--cached"):
        if sensitive(name):
            issues.append(f"Sensitive path in index: {name!r}")
    for flags in [[], ["--cached"]]:
        if git("diff", "--check", *flags, allowed=(0, 2)):
            issues.append("Review Git whitespace or conflict markers " + ("in index" if flags else "in worktree"))
    return issues


RULES = {
    "private key": rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----",
    "provider token": rb"\b(?:gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_[\w]{30,}|sk-(?:proj-)?[\w-]{24,}|AKIA[A-Z0-9]{16}|xox[baprs]-[\w-]{18,})",
    "embedded login": rb"\b[a-z][\w+.-]*://[^\s/:]+:[^\s/@]+@",
    "literal credential": rb"""(?i)(?:^|[\s"'])\w*(?:password|passwd|secret|token|api[_-]?key|signing[_-]?key)["']?\s*[:=]\s*["']?([a-zA-Z0-9_+./=-]{8,})(?:["'\s,]|$)""",
}
PATTERNS = {name: re.compile(expr) for name, expr in RULES.items()}


def matches(blob):
    if b"\0" in blob:
        return
    for number, line in enumerate(blob.splitlines(), 1):
        for label, regex in PATTERNS.items():
            if regex.search(line):
                yield number, label


def scan():
    issues = []
    for sample in [".env", ".env.local", "nested/.env.production", "local.key", "local.pem", "local.p12", "local.pfx", ".env.example"]:
        ignored = bool(git("check-ignore", "--no-index", "--", sample, allowed=(0, 1)))
        if ignored == (sample == ".env.example"):
            issues.append(f"Incorrect ignore behavior: {sample}")
    tracked = set(paths("--cached"))
    visible = tracked | set(paths("--others", "--exclude-standard"))
    for name in sorted(visible):
        if sensitive(name):
            issues.append(f"Exposed sensitive path: {name!r}")
            continue
        file = ROOT / name
        if file.is_file() and file.resolve() == file:
            for line, label in matches(file.read_bytes()):
                issues.append(f"worktree {name!r}:{line} {label}")
    # Inspect the actual index even when a later edit masks a staged secret.
    for line in git("ls-files", "--stage", "-z").split(b"\0"):
        if not line:
            continue
        meta, raw = line.split(b"\t", 1)
        mode, oid, _ = meta.split()
        if mode in (b"100644", b"100755"):
            for n, label in matches(git("cat-file", "blob", oid.decode())):
                issues.append(f"index {os.fsdecode(raw)!r}:{n} {label}")
    return issues


def run(check):
    try:
        issues = check()
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Check unavailable: {exc}") from None
    if issues:
        raise SystemExit("\n".join(issues))
    print(f"PASS {check.__name__}")
