"""Read O*NET importance values (Scale ID IM) from the O*NET text database zip."""
import io, zipfile
import pandas as pd


def read_importance(zip_path, member_dir, files, scale):
    frames, seen = [], set()
    with zipfile.ZipFile(zip_path) as z:
        for f in files:
            with z.open(f"{member_dir}/{f}") as fh:
                df = pd.read_csv(io.TextIOWrapper(fh, encoding="utf-8"), sep="\t", dtype=str)
            df = df[df["Scale ID"] == scale]
            # a name already met in an earlier file keeps that file's element: "Mathematics" is both a skill and a
            # knowledge area; the survey item is the skill (the paper counts 35 skills, Box 1)
            df = df[~df["Element Name"].isin(seen)]
            seen |= set(df["Element Name"])
            frames.append(pd.DataFrame({
                "code": df["O*NET-SOC Code"], "element": df["Element Name"],
                "value": df["Data Value"].astype(float), "file": f}))
    out = pd.concat(frames, ignore_index=True)
    dup = out.duplicated(["code", "element"]).sum()
    assert dup == 0, f"{dup} duplicated code-element pairs"
    return out
