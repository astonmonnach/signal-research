"""Rule 2026-12-14: DOMINO-1's outcomes stay hidden until 60 passing signals, and a mistyped option runs nothing."""
import ast, os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research", "domino", "live.py")


def load():
    """Only the guard functions: importing live.py would load the price files."""
    tree = ast.parse(open(SRC, encoding="utf-8").read())
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in ("bad_args", "may_show"))
            or (isinstance(n, ast.Assign) and any(x in ast.dump(n.targets[0]) for x in ("READ_AT", "VALUE_OPTS")))]
    ns = {}; exec(compile(ast.Module(keep, []), SRC, "exec"), ns); return ns


def test_help_and_typos_are_refused():
    g = load()
    for a in (["--help"], ["-h"], ["--blnd"], ["2026-12-08"], ["--from"], ["--from", "--to"]): assert g["bad_args"](a), a


def test_normal_runs_are_accepted():
    g = load()
    for a in ([], ["--blind"], ["--asof", "2026-12-08"], ["--from", "2026-12-08", "--to", "2026-12-11", "--blind"], ["--check"]): assert not g["bad_args"](a), a


def test_outcomes_hidden_by_default_and_before_the_read():
    g = load()
    assert not g["may_show"]([], 100)
    assert not g["may_show"](["--show-outcomes"], 59)
    assert g["may_show"](["--show-outcomes"], 60)


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"): f(); print("ok", k)
