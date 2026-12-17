"""Run one of the jobs that used to run on GitHub Actions, on this PC instead (the trader's call, 17 Dec 2026: no Actions
minutes left, and the repo stays private). Windows Task Scheduler starts it; see tools/local_jobs_setup.ps1.

    python tools/local_job.py press        # collectors/press_wires.py; files are committed by the next checklist run
    python tools/local_job.py fp2-signal   # FP2 frozen paper test, signal step (about 19:40 UK, inside the NY session)
    python tools/local_job.py fp2-fill     # FP2 fill step (after the US open)
    python tools/local_job.py daily        # the data steps of the old morning/evening jobs, NO Discord posts; then
                                           # privacy check, commit + push those outputs, and publish the public log

Output goes to a log folder in the home directory, outside the repo. FP2 runs keep only errors and the exit code in that
log, never the script's normal output: the FP2 outcomes stay unseen until the pre-registered read. The FP2 log file is
committed and pushed straight away (only that file), as the GitHub job did, so each signal has a timestamped commit.
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)  # no console flash when Task Scheduler starts it
LOGS = Path.home() / "signal-jobs-logs"
FP2_LOG = "research/movers/fp2/live_signals.csv"
JOBS = {
    "press": ["collectors/press_wires.py"],
    "fp2-signal": ["research/movers/fp2/live.py", "signal"],
    "fp2-fill": ["research/movers/fp2/live.py", "fill"],
}
# The data steps of morning-briefing.yml and evening-recap.yml, minus every Discord send (the trader's call, 17 Dec 2026).
DAILY = [["collectors/positions.py"], ["collectors/nq_regime.py"], ["collectors/market_context.py"],
         ["collectors/funding_pot.py"], ["collectors/implied_moves.py"], ["collectors/caps.py"],
         ["ledger/build_verdicts.py"], ["ledger/build_ledger.py"], ["calls/build_calls.py"],
         ["longterm/build_longterm.py"], ["reports/build_scans.py"], ["reports/build_stocks.py"],
         ["reports/build_periodic.py", "--current"]]
DAILY_PATHS = ["watch/", "ledger/", "calls/", "longterm/", "briefings/", "data/press/", "data/context/",
               "data/nq_regime_log.csv", "scans/", "stocks/", "reports/", "recaps/"]


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, creationflags=NO_WINDOW)


def main() -> int:
    job = sys.argv[1] if len(sys.argv) > 1 else ""
    if job == "daily":
        return daily()
    if job not in JOBS:
        print(f"usage: local_job.py {'|'.join(JOBS)}")
        return 2
    LOGS.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    py = Path(sys.executable).with_name("python.exe") if sys.executable.lower().endswith("pythonw.exe") else Path(sys.executable)
    r = subprocess.run([str(py), *JOBS[job]], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=NO_WINDOW)
    lines = [f"== {stamp} {job} exit {r.returncode}"]
    if not job.startswith("fp2"):
        lines.append(r.stdout.strip()[-3000:])
    if r.stderr.strip():
        lines.append("stderr: " + r.stderr.strip()[-3000:])
    if job.startswith("fp2") and r.returncode == 0 and git("status", "--porcelain", "--", FP2_LOG).stdout.strip():
        c = git("commit", "-q", "-m", f"fp2 paper log {stamp} (local)", "--", FP2_LOG)
        lines.append(f"commit exit {c.returncode} {c.stderr.strip()}")
        if c.returncode == 0:
            for _ in range(3):
                p = git("pull", "--rebase", "--autostash", "-q")
                if p.returncode == 0 and git("push", "-q").returncode == 0:
                    lines.append("pushed")
                    break
                git("rebase", "--abort")
            else:
                lines.append("push failed: the commit is local; the next checklist run pushes it")
    with open(LOGS / f"{job.split('-')[0]}.log", "a", encoding="utf-8") as f:
        f.write("\n".join(x for x in lines if x) + "\n")
    return r.returncode


def daily() -> int:
    LOGS.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    py = Path(sys.executable).with_name("python.exe") if sys.executable.lower().endswith("pythonw.exe") else Path(sys.executable)
    out = [f"== {stamp} daily"]
    for step in DAILY:
        r = subprocess.run([str(py), *step], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", creationflags=NO_WINDOW)
        out.append(f"{' '.join(step)}: exit {r.returncode}" + (f" | {r.stderr.strip()[-400:]}" if r.returncode else ""))
    pc = subprocess.run([str(py), "ledger/privacy_check.py"], cwd=ROOT, capture_output=True, text=True,
                        encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
    if pc.returncode:
        out.append("privacy check failed, nothing committed: " + pc.stdout.strip()[-800:])
    else:
        git("add", "-A", "--", *DAILY_PATHS)
        if git("diff", "--cached", "--quiet").returncode:
            c = git("commit", "-q", "-m", f"daily data {stamp[:10]} (local)")
            out.append(f"commit exit {c.returncode}")
            for _ in range(3):
                if git("pull", "--rebase", "--autostash", "-q").returncode == 0 and git("push", "-q").returncode == 0:
                    out.append("pushed")
                    break
                git("rebase", "--abort")
            else:
                out.append("push failed: the commit is local; the next checklist run pushes it")
        pub = subprocess.run([str(py), "tools/publish_public.py"], cwd=ROOT, capture_output=True, text=True,
                             encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
        out.append("public log: " + (pub.stdout.strip() or pub.stderr.strip())[-400:])
    with open(LOGS / "daily.log", "a", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
