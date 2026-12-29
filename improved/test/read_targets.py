"""Targets read from the paper's vector drawings: Figure 5 (PDF page 37) and Figure 3 (PDF page 34).
Test material only: never imported by code/."""
import fitz, csv, os

DARK = (0.0, 0.184, 0.424)
LIGHT = (0.498, 0.659, 0.851)
GRID = (0.918, 0.918, 0.918)
SOC = {"Production": "51", "Construction and Extraction": "47", "Farming, Fishing, and Forestry": "45",
       "Transportation and Material Moving": "53", "Food Preparation and Serving Related Occupations": "35",
       "Installation, Maintenance, and Repair": "49", "Building and Grounds Cleaning and Maintenance": "37",
       "Office and Administrative Support": "43", "Computer and Mathematical": "15",
       "Life, Physical, and Social Science": "19", "Arts, Design, Entertainment, Sports, and Media": "27",
       "Architecture and Engineering": "17", "Protective Service": "33", "Business and Financial Operations": "13",
       "Healthcare Support": "31", "Healthcare Practitioners and Technical Occupations": "29",
       "Sales and Related Occupations": "41", "Community and Social Service": "21", "Legal": "23",
       "Educational Instruction and Library": "25", "Personal Care and Service": "39", "Management": "11"}


def _close(a, b, tol=0.01):
    return a is not None and all(abs(x - y) < tol for x, y in zip(a, b))


def rects(d):
    out, pts = [], []
    for it in d["items"]:
        if it[0] == "re":
            out.append(it[1])
        elif it[0] == "l":
            pts += [it[1], it[2]]
            if len(pts) == 8:
                out.append(fitz.Rect(min(p.x for p in pts), min(p.y for p in pts), max(p.x for p in pts), max(p.y for p in pts)))
                pts = []
    return out


def figure5(pdf):
    p = fitz.open(pdf)[36]
    dr = p.get_drawings()
    grid = [d["rect"] for d in dr if d["type"] == "f" and _close(d.get("fill"), GRID)]
    plot = max(grid, key=lambda r: r.height)
    y0, y35 = plot.y1, plot.y0  # axis 0 at the bottom, 35 at the top (tick labels 0 and 35)
    val = lambda y: (y0 - y) / (y0 - y35) * 35
    bars = {}
    for name, col in (("bottleneck", DARK), ("high", LIGHT)):
        rs = [r for d in dr if d["type"] == "f" and _close(d.get("fill"), col) for r in rects(d) if r.height > 0 and r.y1 > y35]
        rs = [r for r in rs if abs(r.y1 - y0) < 0.5 or r.y0 < y0 - 0.5]
        rs.sort(key=lambda r: r.x0)
        bars[name] = [val(r.y0) for r in rs if r.y1 > plot.y0 + 5]
    order = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "fig5_order.tsv")), delimiter="\t"))
    assert len(bars["high"]) == len(bars["bottleneck"]) == len(order) == 22, (len(bars["high"]), len(bars["bottleneck"]))
    return {o["soc_group"]: {"high": h, "bottleneck": b, "position": int(o["position"])}
            for o, h, b in zip(order, bars["high"], bars["bottleneck"])}


def figure3(pdf):
    p = fitz.open(pdf)[33]
    dr = p.get_drawings()
    ticks, labels = {}, []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip(); bb = l["bbox"]
            if t in ("2", "3") and 590 < bb[1] < 610:
                ticks[t] = (bb[0] + bb[2]) / 2
            if t in SOC:
                labels.append((t, (bb[1] + bb[3]) / 2))
    rs = [r for d in dr if d["type"] == "f" and _close(d.get("fill"), DARK) for r in rects(d) if r.width > 1 and r.y0 > 300]
    out = {}
    for t, yc in labels:
        r = min(rs, key=lambda r: abs((r.y0 + r.y1) / 2 - yc))
        assert abs((r.y0 + r.y1) / 2 - yc) < 3, t
        out[SOC[t]] = 2 + (r.x1 - ticks["2"]) / (ticks["3"] - ticks["2"])
    assert len(out) == 22, len(out)
    return out


if __name__ == "__main__":
    import sys
    f5 = figure5(sys.argv[1])
    for g, v in sorted(f5.items(), key=lambda kv: kv[1]["position"]):
        print(g, "%.2f %.2f" % (v["high"], v["bottleneck"]))
    f3 = figure3(sys.argv[1])
    for g, v in sorted(f3.items(), key=lambda kv: -kv[1]):
        print(g, "%.3f" % v)
