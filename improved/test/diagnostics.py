"""Diagnostics run AFTER the frozen result, to explain misses. Never used for the level.
Usage: python3 test/diagnostics.py <inputs folder> <scratch folder>"""
import os, sys, copy, importlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "code")); sys.path.insert(0, here)
import pandas as pd
import settings as S
import run_all
from read_targets import figure5, figure3
from onet import read_importance

inp, scratch = sys.argv[1], sys.argv[2]
t5 = figure5(os.path.join(inp, "paper.pdf")); t3 = figure3(os.path.join(inp, "paper.pdf"))
out = []
for col in ("mean_importance", "mean_share", "soc6_then_mean"):
    import types
    s = types.SimpleNamespace()
    for k in dir(S):
        if k.isupper(): setattr(s, k, getattr(S, k))
    s.COLLAPSE = col
    r, f5, f3 = run_all.main(inp, os.path.join(scratch, col), s)
    f5 = f5.set_index("group")
    v = {g: round(f5.loc[g, "share_high"], 2) for g in ["51", "47", "45", "53"]}
    n = sum(abs(f5.loc[g, "share_high"] - t5[g]["high"]) <= 0.04 * t5[g]["high"] and round(f5.loc[g, "share_high"]) == round(t5[g]["high"]) for g in t5)
    out.append(f"collapse {col}: four groups {v}; high bars passing {n} of 22")
# only the O*NET-SOC codes ending in .00 (SOC occupations themselves), frozen collapse; found by the second check after the result
s = types.SimpleNamespace(**{k: getattr(S, k) for k in dir(S) if k.isupper()}); s.OCCUPATIONS = "soc_only"
r0, f5, f3 = run_all.main(inp, os.path.join(scratch, "soc_only"), s)
f5 = f5.set_index("group")
v = {g: round(f5.loc[g, "share_high"], 2) for g in ["51", "47", "45", "53"]}
okf = lambda a, b: abs(a - b) <= 0.04 * b and round(a) == round(b)
n = sum(okf(f5.loc[g, "share_high"], t5[g]["high"]) for g in t5); nb = sum(okf(f5.loc[g, "share_bottleneck"], t5[g]["bottleneck"]) for g in t5)
out.append(f"occupations soc_only (codes ending in .00), collapse mean_importance: four groups {v}; high bars passing {n} of 22; bottleneck bars passing {nb} of 22")
# items near the importance cut in group 47 under the frozen collapse
r = pd.read_csv(os.path.join(scratch, "mean_importance", "item_ratings.tsv"), sep="\t").dropna(subset=["element"])
imp = read_importance(os.path.join(inp, "raw", "db_26_2_text.zip"), S.ONET_ZIP_MEMBER_DIR, S.ONET_FILES, S.ONET_SCALE)
imp = imp[imp["element"].isin(r["element"])]
wide = imp.pivot(index="code", columns="element", values="value")
for g in ["47", "11", "15", "29", "41"]:
    prof = wide[wide.index.str[:2] == g].mean()
    near = prof[(prof > 2.9) & (prof < 3.1)].sort_values()
    flags = r.set_index("element")
    out.append(f"group {g}: items with mean importance in (2.9, 3.1): " + "; ".join(
        f"{e} {v:.3f}{' [high]' if flags.loc[e, 'high'] else ''}{' [bottleneck]' if flags.loc[e, 'bottleneck'] else ''}" for e, v in near.items()))
# Figure 3 with importance shifted to start at zero before the standardisation
mean = r.set_index("element").loc[wide.columns, "mean"]
for shift in (0, 1):
    w = wide - shift
    deg = ((w.div(w.sum(axis=1), axis=0)) * mean).sum(axis=1)
    g3 = deg.groupby(wide.index.str[:2]).mean()
    n = sum(abs(g3[g] - t3[g]) <= 0.04 * t3[g] and round(g3[g], 1) == round(t3[g], 1) for g in t3)
    out.append(f"Figure 3 with importance minus {shift}: {n} of 22 pass; 47 ours {g3['47']:.3f} paper {t3['47']:.3f}; 21 ours {g3['21']:.3f} paper {t3['21']:.3f}")
open(os.path.join(scratch, "diagnostics.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
