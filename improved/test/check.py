"""Compare our outputs with the paper's figures. Usage: python3 test/check.py <inputs folder> <out folder>
Writes <out>/checks.txt. Rule fixed before any result: within 4 percent and same rounded whole number."""
import os, sys, math, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from read_targets import figure5, figure3

AT_RISK = ["51", "47", "45", "53"]
PARA44 = {  # paragraph 44 (PDF pages 36 and 37): high automatability items named for four groups
    "35": {"Information Ordering", "Near Vision"},
    "37": {"Near Vision", "Static Strength"},
    "43": {"Near Vision", "Selective Attention", "Information Ordering"},
    "15": {"Number Facility", "Near Vision", "Information Ordering", "Selective Attention"},
}


def match(ours, target, digits=0):
    within = abs(ours - target) <= 0.04 * abs(target)
    same = round(ours, digits) == round(target, digits)
    return within and same


def run(inp, out):
    t5 = figure5(os.path.join(inp, "paper.pdf"))
    t3 = figure3(os.path.join(inp, "paper.pdf"))
    o5 = pd.read_csv(os.path.join(out, "figure5_ours.tsv"), sep="\t", dtype={"group": str}).set_index("group")
    o3 = pd.read_csv(os.path.join(out, "figure3_ours.tsv"), sep="\t", dtype={"group": str}).set_index("group")
    lines, main_ok = [], True
    lines.append("MAIN NUMBER: share of highly automatable items among important items, Figure 5, four groups at highest risk")
    for g in AT_RISK:
        a, b = o5.loc[g, "share_high"], t5[g]["high"]
        ok = match(a, b); main_ok &= ok
        lines.append(f"  group {g}: ours {a:.2f}  paper {b:.2f}  diff {100*(a-b)/b:+.1f}%  {'PASS' if ok else 'FAIL'}")
    vals = [o5.loc[g, "share_high"] for g in AT_RISK]
    lo, hi = math.floor(min(vals)), math.ceil(max(vals))
    rng_ok = (lo, hi) == (18, 27)
    lines.append(f"  range (floor of min, ceiling of max): ours {lo} to {hi}  abstract 18 to 27  {'PASS' if rng_ok else 'FAIL'}")
    lines.append(f"  range to the nearest whole number: ours {round(min(vals))} to {round(max(vals))}; the paper's own bars give "
                 f"{round(min(t5[g]['high'] for g in AT_RISK))} to {round(max(t5[g]['high'] for g in AT_RISK))}")
    lines.append(f"MAIN NUMBER: {'MATCH' if main_ok else 'MISS'} (all four bars must pass)")
    for col, key in (("share_high", "high"), ("share_bottleneck", "bottleneck")):
        n = sum(match(o5.loc[g, col], t5[g][key]) for g in t5)
        lines.append(f"SECONDARY Figure 5 {key} bars, 22 groups: {n} of 22 pass")
        for g in sorted(t5, key=lambda g: t5[g]["position"]):
            a, b = o5.loc[g, col], t5[g][key]
            lines.append(f"  {g}: ours {a:.2f} paper {b:.2f} {'PASS' if match(a, b) else 'FAIL'}")
    lines.append("SECONDARY paragraph 44, high automatability items named for four groups")
    for g, want in PARA44.items():
        got = set(str(o5.loc[g, "high_items"]).split("; "))
        lines.append(f"  {g}: paper {sorted(want)} ours {sorted(got)} {'PASS' if got == want else 'FAIL'}")
    n = sum(match(o3.loc[g, "degree"], t3[g], 1) for g in t3)
    lines.append(f"SECONDARY Figure 3 degree of automatability, 22 groups (within 4 percent and same first decimal): {n} of 22 pass")
    rank_o = list(o3["degree"].sort_values(ascending=False).index)
    rank_t = sorted(t3, key=lambda g: -t3[g])
    lines.append(f"  four highest groups: ours {rank_o[:4]} paper {rank_t[:4]}; same order of all 22: {rank_o == rank_t}")
    for g in rank_t:
        lines.append(f"  {g}: ours {o3.loc[g, 'degree']:.3f} paper {t3[g]:.3f} {'PASS' if match(o3.loc[g, 'degree'], t3[g], 1) else 'FAIL'}")
    # checks.txt keeps the main number and the counts; the bar-by-bar pairs repeat the paper's figures row by row and go to
    # checks_detail.txt, which a run writes on the reader's machine and git ignores
    import re
    open(os.path.join(out, "checks_detail.txt"), "w").write("\n".join(lines) + "\n")
    open(os.path.join(out, "checks.txt"), "w").write("\n".join(l for l in lines if not re.match(r"  \d\d: ours", l)) + "\n")
    return main_ok, lines


if __name__ == "__main__":
    ok, lines = run(sys.argv[1], sys.argv[2])
    print("\n".join(lines[:8]))
