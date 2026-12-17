"""Copy the docs and logs (never the code) from this private repo into the public log repo, then commit and push it.

The trader's call, 17 Dec 2026: the code stays private (this repo, plus a backup outside any repo), and only docs and
logs go public, in a separate repo with its own fresh history so no code ever appears in it.

Run:  python tools/publish_public.py [PUBLIC_REPO_DIR] [--no-push]
      (default PUBLIC_REPO_DIR is ../signal-research-public, a clone of the public repo)

What is published: every tracked file except code (.py .gs .sql .yml .yaml .sh .ps1), .github/, .claude/, tests/, site/
(the builder), the personal trade journal (journal/) and watch/positions.md. The public repo keeps its own README.md.
Files deleted here are deleted there. The privacy checks from ledger/privacy_check.py run on everything copied; any
hit stops the publish before anything is committed.
"""
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ledger"))
from privacy_check import CHECKS, FILE_SKIP, POUND_SKIP  # noqa: E402

CODE_EXT = (".py", ".gs", ".sql", ".yml", ".yaml", ".sh", ".ps1", ".pyc")
SKIP_DIRS = (".github/", ".claude/", "tests/", "site/", "journal/", "__pycache__/")
SKIP_FILES = {"README.md", ".gitignore", "watch/positions.md"}
KEEP_IN_PUBLIC = {"README.md", ".gitattributes"}


def published(f: str) -> bool:
    if not f or f in SKIP_FILES or f.endswith(CODE_EXT) or f.endswith("/.gitignore"):
        return False
    return not f.startswith(SKIP_DIRS)


def privacy_problems(dst: Path, files: list[str]) -> list[str]:
    out = []
    for f in files:
        if f in FILE_SKIP or f.endswith((".png", ".jpg", ".parquet", ".gz", ".zip")):
            continue
        try:
            text = (dst / f).read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for name, rx in CHECKS:
            if name.startswith("personal trade size") and f.startswith(POUND_SKIP):
                continue
            for m in rx.finditer(text):
                out.append(f"{f}:{text.count(chr(10), 0, m.start()) + 1}: {name}: {m.group(0)!r}")
    return out


def git(dst: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=dst, capture_output=True, text=True)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dst = Path(args[0]) if args else ROOT.parent / "signal-research-public"
    if not (dst / ".git").exists():
        sys.exit(f"{dst} is not a git clone of the public repo")
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    files = sorted(f for f in tracked if published(f) and (ROOT / f).is_file())

    # mirror: copy what is published, remove what no longer is
    want = set(files)
    for p in dst.rglob("*"):
        rel = p.relative_to(dst).as_posix()
        if p.is_file() and not rel.startswith(".git/") and rel not in want and rel not in KEEP_IN_PUBLIC:
            p.unlink()
    for f in files:
        (dst / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, dst / f)
    for d in sorted((p for p in dst.rglob("*") if p.is_dir() and ".git" not in p.parts), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()

    leaked = [f for f in files if f.endswith(CODE_EXT)]
    problems = privacy_problems(dst, files) + [f"{f}: code file" for f in leaked]
    if problems:
        print("\n".join(problems))
        sys.exit("publish stopped: fix the problems above (nothing was committed)")

    git(dst, "add", "-A")
    if git(dst, "diff", "--cached", "--quiet").returncode == 0:
        print(f"public log: {len(files)} files, nothing new")
        return
    msg = f"Research log update {date.today().isoformat()}"
    r = git(dst, "commit", "-q", "-m", msg)
    if r.returncode:
        sys.exit(r.stderr)
    print(f"public log: {len(files)} files, committed '{msg}'")
    if "--no-push" in sys.argv:
        return
    for cmd in (("pull", "--rebase", "-q"), ("push", "-q")):
        r = git(dst, *cmd)
        if r.returncode:
            sys.exit(f"git {' '.join(cmd)} failed: {r.stderr.strip()}")
    print("pushed")


if __name__ == "__main__":
    main()
