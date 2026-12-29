# Highly automatable skills and abilities by occupation group: a rebuild of Figure 5

Lassébie and Quintini, OECD Social, Employment and Migration Working Papers No. 282, 2022. The report is in [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

**Result: Production 26.32 (paper 26.30), Construction and Extraction 22.22 (23.08), Farming, Fishing, and Forestry 20.00 (19.98),
Transportation and Material Moving 18.52 (18.51). Three of four groups match in the form fixed before any result. The form chosen after
the miss (only the O*NET codes ending in .00) gives 23.08 for Construction and Extraction and matches all four.**

## Run

Put the two inputs named in `inputs/SOURCES.tsv` in `inputs/` (the paper as `paper.pdf`, the O*NET zip as `raw/db_26_2_text.zip`). Then, from this folder:

    python3 code/run_all.py inputs

## Scripts

- `code/settings.py`: every open choice, as a named switch, with its place in the paper.
- `code/read_ratings.py`: reads the mean rating of each survey item off Figures 1 and 2 of the PDF.
- `code/onet.py`: reads the O*NET importance values.
- `code/shares.py`: the shares by SOC major group (Figure 5) and the degree of automatability (Figure 3).
- `code/run_all.py`: the one command; checks the two inputs by sha256 and prints both forms, the frozen one first.
- `test/read_targets.py`, `test/fig5_order.tsv`, `test/check.py`: read the paper's Figure 3 and Figure 5 bars from the PDF and compare.
- `test/planted.py`: planted errors that must be caught. `test/diagnostics.py`: diagnostics run after the result, never used for the score.

## Not in this repository

- The paper and the O*NET files. `run_all.py` stops with a one-line message that says what is missing and where to get it.
- `item_ratings.tsv` and `checks_detail.txt` in `out/` and `out/soc_only/`, written by a run and ignored by git: the values read off the paper's figures.

The choices are in `out/choices.tsv`.
