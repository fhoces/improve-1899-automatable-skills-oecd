"""One command: python3 code/run_all.py <inputs folder> [<out folder>]
Inputs folder must hold paper.pdf (the authors' working paper) and raw/db_26_2_text.zip (O*NET 26.2)."""
import os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import settings as S
from read_ratings import read_ratings
from onet import read_importance
from shares import figure5, figure3


def need(path):
    if not os.path.exists(path):
        sys.exit(f"STOP: input missing: {path} (see inputs/SOURCES.tsv for its public address)")
    return path


def checked(path, sha, url):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if h != sha:
        sys.exit(f"STOP: {path} is not the file used (sha256 {h}, expected {sha}). Download it from {url}")
    return path


def main(inp, out, s=S):
    os.makedirs(out, exist_ok=True)
    pdf = checked(need(os.path.join(inp, "paper.pdf")), s.PAPER_SHA256, s.PAPER_URL)
    zp = checked(need(os.path.join(inp, "raw", "db_26_2_text.zip")), s.ONET_SHA256, s.ONET_URL)
    # 1. expert means per item, read off Figures 1 and 2
    r = pd.DataFrame(read_ratings(pdf, s.RATING_PAGES))
    assert len(r) == s.EXPECTED_SURVEY_ITEMS, f"{len(r)} survey items read"
    r["high"] = r["mean"] >= s.HIGH_CUT - s.READ_TOLERANCE
    r["bottleneck"] = r["mean"] <= s.BOTTLENECK_CUT + s.READ_TOLERANCE
    # the blue box of Figure 2 marks the highly automatable items, that of Figure 1 the bottlenecks
    box_high = r["in_box"] & (r["page"] == s.RATING_PAGES[1])
    box_bott = r["in_box"] & (r["page"] == s.RATING_PAGES[0])
    assert (box_high == r["high"]).all() and (box_bott == r["bottleneck"]).all(), "flags differ from the blue boxes"
    assert r["high"].sum() == s.EXPECTED_HIGH_ITEMS, f"{r['high'].sum()} highly automatable items"
    assert r["bottleneck"].sum() == s.EXPECTED_BOTTLENECK_ITEMS, f"{r['bottleneck'].sum()} bottleneck items"
    # 2. O*NET importance
    imp = read_importance(zp, s.ONET_ZIP_MEMBER_DIR, s.ONET_FILES, s.ONET_SCALE)
    names = {e.lower(): e for e in imp["element"].unique()}
    r["key"] = r["item"].str.lower().map(lambda k: s.ALIASES.get(k, k))
    r["element"] = r["key"].map(names)
    r = r.drop(columns="key")
    # the expert means read off the paper's figures: written on the reader's machine, ignored by git, never published
    r.to_csv(os.path.join(out, "item_ratings.tsv"), sep="\t", index=False, float_format="%.4f")
    items = r.dropna(subset=["element"])
    assert len(items) == s.EXPECTED_MATCHED_ITEMS, f"{len(items)} items matched to O*NET"
    imp = imp[imp["element"].isin(items["element"])]
    if s.OCCUPATIONS == "soc_only":
        imp = imp[imp["code"].str.endswith(".00")]
    elif s.OCCUPATIONS != "all":
        raise ValueError(s.OCCUPATIONS)
    # 3. shares by SOC major group (Figure 5) and degree of automatability (Figure 3)
    f5 = figure5(imp, items, s)
    f5.to_csv(os.path.join(out, "figure5_ours.tsv"), sep="\t", index=False, float_format="%.4f")
    f3 = figure3(imp, items, s)
    f3.to_csv(os.path.join(out, "figure3_ours.tsv"), sep="\t", index=False, float_format="%.4f")
    risk = f5.set_index("group").loc[s.AT_RISK_GROUPS, "share_high"]
    with open(os.path.join(out, "main_number.txt"), "w") as fh:
        fh.write(f"collapse={s.COLLAPSE}\n")
        for g, v in risk.items():
            fh.write(f"group {g}\tshare_high {v:.4f}\n")
        fh.write(f"range {risk.min():.4f} to {risk.max():.4f}\n")
    return r, f5, f3


def both_forms(inp, out):
    """The frozen form first, then the form chosen after the miss (only the O*NET-SOC codes ending in .00), each judged by the frozen rule."""
    import types
    test_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "test")
    has_check = os.path.exists(os.path.join(test_dir, "check.py"))
    if has_check:
        sys.path.insert(0, test_dir)
        import check
    forms = [("FORM 1, frozen before any result: all O*NET-SOC codes (873)", "all", out),
             ("FORM 2, chosen after the miss: only the O*NET-SOC codes ending in .00 (the only change)", "soc_only", os.path.join(out, "soc_only"))]
    text, shown = [], []
    for title, occ, o in forms:
        s = types.SimpleNamespace(**{k: getattr(S, k) for k in dir(S) if k.isupper()}); s.OCCUPATIONS = occ
        main(inp, o, s)
        block = [title] + open(os.path.join(o, "main_number.txt")).read().splitlines()
        if has_check:
            ok, lines = check.run(inp, o)
            block += [l for l in lines[1:8] if not l.startswith("MAIN NUMBER:")]
            block.append(f"result by the frozen rule: {'MATCH' if ok else 'MISS'} (all four bars must pass)")
            block += [l for l in lines if l.startswith("SECONDARY Figure 5")]
        text += block + [""]
    open(os.path.join(out, "main_number.txt"), "w").write("\n".join(text))
    return "\n".join(text)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: python3 code/run_all.py <inputs folder> [<out folder>]")
    inp = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
    print(both_forms(inp, out))
