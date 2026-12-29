"""Run one of the jobs that used to run on GitHub Actions, on this PC instead (the trader's call, 17 Dec 2026: no Actions
minutes left, and the repo stays private). Windows Task Scheduler starts it; see tools/local_jobs_setup.ps1.

    python tools/local_job.py press        # collectors/press_wires.py; files are committed by the next checklist run
    python tools/local_job.py fp2-signal   # FP2 signal step. Since 29 Dec 2026 it runs on GitHub (fp2-paper.yml), not here;
    python tools/local_job.py fp2-fill     # the PC tasks are disabled. Never run either by hand (frozen test).
    python tools/local_job.py fp2-check    # lists weekdays from 18 Dec 2026 with no on-time FP2 signal run, on the PC or
                                           # on GitHub (rules 2026-12-19, 2026-12-21)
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
    if job == "fp2-check":
        missed = fp2_missed()
        print("FP2 signal runs MISSED: " + ", ".join(missed) if missed else "FP2 signal runs: none missed")
        return 1 if missed else 0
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


# Rule 2026-12-19 (FP2): the PC was off at 19:40 UTC on Fri 18 Dec 2026, so that day's signal run never happened and
# nothing said so. Every weekday from the move to the PC must have an fp2-signal entry in the job log; a missing one is
# reported by the daily job and by the research checklist. US market holidays have no session.
FP2_FROM = "2026-12-18"
US_HOLIDAYS = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18",
               "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24"}


def in_session(t: datetime) -> bool:
    return t.weekday() < 5 and 9 * 60 + 30 <= t.hour * 60 + t.minute < 16 * 60


def github_signal_days(ny) -> set[str] | None:
    """New York dates with a successful scheduled FP2 signal run on GitHub that started inside that day's session.
    Reads only run metadata (title, start time, result) from the public API, never a run's log. None if unreachable."""
    import json
    import urllib.request
    days, page = set(), 1
    while page <= 5:
        url = ("https://api.github.com/repos/astonmonnach/signal-research/actions/workflows/fp2-paper.yml/runs"
               f"?per_page=100&page={page}&created=%3E%3D{FP2_FROM}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "fp2-check", "Accept": "application/vnd.github+json"})
            runs = json.load(urllib.request.urlopen(req, timeout=20)).get("workflow_runs", [])
        except Exception:
            return None
        for x in runs:
            if "signal" not in x.get("display_title", "") or x.get("conclusion") != "success" or not x.get("run_started_at"):
                continue
            t = datetime.strptime(x["run_started_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(ny)
            if in_session(t):
                days.add(t.strftime("%Y-%m-%d"))
        if len(runs) < 100:
            break
        page += 1
    return days


def fp2_missed() -> list[str]:
    from datetime import date, timedelta
    from zoneinfo import ZoneInfo
    ny = ZoneInfo("America/New_York")
    ran = set()
    gh = github_signal_days(ny)   # 29 Dec 2026: the signal step is back on GitHub
    if gh is None:
        print("fp2-check: GitHub run list unreachable; only the PC log was checked")
    else:
        ran |= gh
    log = LOGS / "fp2.log"
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            # Rule 2026-12-21: a run counts only if it exited 0 during that day's New York session (09:30 to 16:00).
            # A crashed run (21 Dec: Nasdaq 403) or a late Task Scheduler catch-up is a missed day, not a run.
            if not (line.startswith("== ") and " fp2-signal " in line and line.rstrip().endswith("exit 0")):
                continue
            try:
                t = datetime.strptime(line[3:20], "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc).astimezone(ny)
            except ValueError:
                continue
            if in_session(t):
                ran.add(t.strftime("%Y-%m-%d"))
    now = datetime.now(timezone.utc)
    last = now.date() if now.hour * 60 + now.minute >= 20 * 60 else now.date() - timedelta(days=1)
    d, out = date.fromisoformat(FP2_FROM), []
    while d <= last:
        if d.weekday() < 5 and d.isoformat() not in US_HOLIDAYS and d.isoformat() not in ran:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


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
    missed = fp2_missed()
    out.append("FP2 signal runs MISSED (no on-time run on the PC or GitHub): " + ", ".join(missed) if missed else "FP2 signal runs: none missed")
    with open(LOGS / "daily.log", "a", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
