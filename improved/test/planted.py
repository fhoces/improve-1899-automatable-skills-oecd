"""Planted errors: each must be caught (the run stops, or fewer bars pass than in the frozen build).
Usage: python3 test/planted.py <inputs folder> <scratch folder>"""
import os, sys, types
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "code")); sys.path.insert(0, here)
import settings as S
import run_all, shares
from read_targets import figure5

inp, scratch = sys.argv[1], sys.argv[2]
t5 = figure5(os.path.join(inp, "paper.pdf"))
ok = lambda a, b: abs(a - b) <= 0.04 * b and round(a) == round(b)


def score(s, tag):
    try:
        _, f5, _ = run_all.main(inp, os.path.join(scratch, tag), s)
    except (AssertionError, KeyError) as e:
        return None, f"stopped: {type(e).__name__} {e}"
    f5 = f5.set_index("group")
    main = sum(ok(f5.loc[g, "share_high"], t5[g]["high"]) for g in ["51", "47", "45", "53"])
    allb = sum(ok(f5.loc[g, "share_high"], t5[g]["high"]) for g in t5)
    return (main, allb), f"main bars passing {main} of 4, all high bars {allb} of 22"


def settings(**kw):
    s = types.SimpleNamespace(**{k: getattr(S, k) for k in dir(S) if k.isupper()}); s.__dict__.update(kw); return s


base, msg = score(settings(), "base")
lines = [f"frozen build: {msg}"]
plants = {
    "important >= 3 instead of > 3 (wrong filter)": settings(IMPORTANT_STRICT=False),
    "high cut 3.0 instead of 3.5 (wrong filter)": settings(HIGH_CUT=3.0),
    "share weighted by importance instead of a count (wrong weight)": settings(SHARE_WEIGHTED=True),
    "mean of shares over codes (wrong aggregation)": settings(COLLAPSE="mean_share"),
    "groups by the first digit of the code (wrong merge key)": settings(GROUP_DIGITS=1),
}
all_caught = True
for name, s in plants.items():
    res, msg = score(s, "plant")
    caught = res is None or res[0] < base[0] or res[1] < base[1]
    all_caught &= caught
    lines.append(f"{name}: {msg}: {'CAUGHT' if caught else 'NOT CAUGHT'}")
# wrong merge key: ratings joined to O*NET elements shifted by one item
orig = run_all.read_ratings
def shifted(pdf, pages):
    r = orig(pdf, pages); names = [x["item"] for x in r]
    for i, x in enumerate(r): x["item"] = names[(i + 1) % len(names)]
    return r
run_all.read_ratings = shifted
res, msg = score(settings(), "plant")
run_all.read_ratings = orig
caught = res is None or res[0] < base[0] or res[1] < base[1]; all_caught &= caught
lines.append(f"item ratings joined to the wrong item (wrong merge key): {msg}: {'CAUGHT' if caught else 'NOT CAUGHT'}")
lines.append("ALL PLANTED ERRORS CAUGHT" if all_caught else "SOME PLANTED ERROR NOT CAUGHT")
print("\n".join(lines))
