# Improvement of "What skills and abilities can automation technologies replicate and what does it mean for workers?: New evidence" (Lassébie and Quintini)

Julie Lassébie and Glenda Quintini, OECD Social, Employment and Migration Working Papers No. 282, 2022, https://doi.org/10.1787/646aad77-en.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code that computes the
paper's main result, the share of important skills and abilities that are highly automatable in the four occupation groups most at risk
(Figure 5; "18 to 27%" in the abstract), from the public O*NET 26.2 database and the experts' mean ratings as drawn in Figures 1 and 2 of the
paper. In the form fixed before any result, three of the four groups match; Construction and Extraction gives 22.2 percent against 23.1, a miss.
A form found after the miss, which keeps only the O*NET codes that are SOC occupations themselves, matches all four groups (23.1 for
Construction and Extraction) and all 22 bars of the figure; by the census rule on such forms the study scores 5 of 6. Everything is in `improved/`. It holds none of the authors' materials and no input data.

## The expert ratings and the figures

The experts' answers to the authors' survey are not public. The paper draws the mean rating of each of the 98 survey items in Figures 1 and 2.
The code reads those drawings from the paper's PDF each time it runs. **Running it writes the values read from the figures to
`improved/out/item_ratings.tsv` on your own machine, and the bar-by-bar comparison with the paper to `improved/out/checks_detail.txt`.**
This repository holds none of those values, and git ignores both files. Do not publish them.

## Where to get the original materials

- **The paper**: the OECD publication page, https://doi.org/10.1787/646aad77-en. The PDF is
  https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/12/what-skills-and-abilities-can-automation-technologies-replicate-and-what-does-it-mean-for-workers_262a2818/646aad77-en.pdf.
  The OECD site may refuse scripts: download it in a browser. The authors published no code and no data for it. Section 2 of the report lists
  the places searched.
- **O*NET 26.2** (February 2022, public, CC BY 4.0): https://www.onetcenter.org/dl_files/database/db_26_2_text.zip.
- **The experts' answers**: not public. They are not needed here.

The checksums of both files are in `improved/inputs/SOURCES.tsv`. The code stops when a file differs from the one used.

## Running

Python 3.11 with PyMuPDF 1.27 and pandas 2.2. Put the paper at `improved/inputs/paper.pdf` and the O*NET zip at
`improved/inputs/raw/db_26_2_text.zip`. From `improved/`:

    python3 code/run_all.py inputs                  # both forms and the checks, under a minute
    python3 test/planted.py inputs <scratch folder> # planted errors
    python3 test/diagnostics.py inputs <scratch folder>

See `improved/README.md` for the scripts.

**30 December 2026.** The mark "form chosen after the miss" was dropped: under the census project's match rule since 29 December 2026 (within 10 percent of the printed number, same direction) the form fixed before the run matches on its own, and the level, 5 of 6, rests on it. The form found afterwards stays on record as a diagnostic. See the note of 30 December 2026 in the report.
