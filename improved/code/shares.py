"""Shares of highly automatable and bottleneck items among important items, by SOC major group (Figure 5),
and the degree of automatability by group (Figure 3, equation 2)."""
import pandas as pd


def important(values, s):
    return values > s.IMPORTANT_ABOVE if s.IMPORTANT_STRICT else values >= s.IMPORTANT_ABOVE


def _share(imp_mask, flag, weights):
    if weights is None:
        n = imp_mask.sum()
        return 100.0 * (imp_mask & flag).sum() / n if n else float("nan")
    w = weights.where(imp_mask, 0.0)
    return 100.0 * w[flag].sum() / w.sum()


def figure5(imp, items, s):
    """imp: long table code, element, value (matched items only). items: element -> high, bottleneck flags."""
    wide = imp.pivot(index="code", columns="element", values="value")
    assert wide.notna().all().all(), "missing importance values"
    high = items.set_index("element").loc[wide.columns, "high"]
    bott = items.set_index("element").loc[wide.columns, "bottleneck"]
    group = wide.index.str[: s.GROUP_DIGITS]
    rows = []
    for g, block in wide.groupby(group):
        if s.COLLAPSE == "mean_importance":
            prof = block.mean(axis=0)
        elif s.COLLAPSE == "soc6_then_mean":
            prof = block.groupby(block.index.str[:7]).mean().mean(axis=0)
        elif s.COLLAPSE == "mean_share":
            prof = None
        else:
            raise ValueError(s.COLLAPSE)
        if prof is not None:
            m = important(prof, s)
            w = prof if s.SHARE_WEIGHTED else None
            sh, sb = _share(m, high, w), _share(m, bott, w)
            hi_items = sorted(prof.index[m & high]); bo_items = sorted(prof.index[m & bott])
            n_imp = int(m.sum())
        else:
            per = []
            for _, r in block.iterrows():
                m = important(r, s)
                w = r if s.SHARE_WEIGHTED else None
                per.append((_share(m, high, w), _share(m, bott, w)))
            per = pd.DataFrame(per, columns=["h", "b"])
            sh, sb = per["h"].mean(), per["b"].mean()
            hi_items = bo_items = []; n_imp = float("nan")
        rows.append({"group": g, "n_codes": len(block), "n_important": n_imp,
                     "share_high": sh, "share_bottleneck": sb,
                     "high_items": "; ".join(hi_items), "bottleneck_items": "; ".join(bo_items)})
    return pd.DataFrame(rows)


def figure3(imp, items, s):
    wide = imp.pivot(index="code", columns="element", values="value")
    mean = items.set_index("element").loc[wide.columns, "mean"]
    std = wide.div(wide.sum(axis=1), axis=0) * 100          # paragraph 24: sum to 100 in each occupation
    degree = (std * mean).sum(axis=1) / 100                 # equation (2), on the 1 to 5 scale of the means
    out = degree.groupby(wide.index.str[: s.GROUP_DIGITS]).mean().rename("degree").reset_index()
    out.columns = ["group", "degree"]
    return out
