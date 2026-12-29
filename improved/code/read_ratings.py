"""Read the expert mean of each survey item off Figures 1 and 2 of the paper (vector drawing).
Each item label is text; the mean is the centre of the dark-blue square marker on the same row."""
import fitz

MEAN_FILL = (0.0, 0.184, 0.424)
GRID_FILL = (0.918, 0.918, 0.918)
BOX_COLOR = (0.22, 0.365, 0.541)


def _close(a, b, tol=0.01):
    return a is not None and b is not None and all(abs(x - y) < tol for x, y in zip(a, b))


def read_page(page):
    dr = page.get_drawings()
    grid = [d["rect"] for d in dr if d["type"] == "f" and _close(d.get("fill"), GRID_FILL)]
    assert len(grid) == 1, "plot area not found"
    x0, x5 = grid[0].x0, grid[0].x1
    # the tick labels "0" and "5" must sit on the ends of the plot area
    ticks = {}
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t in ("0", "5") and l["bbox"][1] < grid[0].y0:
                ticks[t] = (l["bbox"][0] + l["bbox"][2]) / 2
    assert abs(ticks["0"] - x0) < 1.5 and abs(ticks["5"] - x5) < 1.5, "axis ends do not match tick labels"
    squares = [d["rect"] for d in dr if d["type"] == "fs" and _close(d.get("fill"), MEAN_FILL)]
    boxes = [d["rect"] for d in dr if d["type"] == "s" and _close(d.get("color"), BOX_COLOR)]
    labels = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            bb = l["bbox"]
            if t and bb[2] < x0 + 3 and grid[0].y0 - 2 < bb[1] and bb[3] < grid[0].y1 + 2:
                labels.append((t, (bb[1] + bb[3]) / 2))
    rows = []
    for t, yc in labels:
        sq = min(squares, key=lambda r: abs((r.y0 + r.y1) / 2 - yc))
        assert abs((sq.y0 + sq.y1) / 2 - yc) < 3, f"no marker on the row of {t}"
        mean = ((sq.x0 + sq.x1) / 2 - x0) / (x5 - x0) * 5
        in_box = any(bx.y0 <= yc <= bx.y1 for bx in boxes)
        rows.append({"item": t, "mean": mean, "in_box": in_box, "page": page.number + 1})
    assert len(rows) == len(squares), "labels and markers do not pair one to one"
    return rows


def read_ratings(pdf_path, pages):
    doc = fitz.open(pdf_path)
    out = []
    for p in pages:
        out += read_page(doc[p - 1])
    return out
