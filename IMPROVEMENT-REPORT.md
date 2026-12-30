# Improvement report: skills and abilities that automation can replicate (OECD, 2022)

| | |
|---|---|
| Study | What skills and abilities can automation technologies replicate and what does it mean for workers?: New evidence |
| Authors | Julie Lassébie and Glenda Quintini, 2022 |
| Version used | OECD Social, Employment and Migration Working Papers No. 282, 9 December 2022, https://doi.org/10.1787/646aad77-en |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 5 of 6: the chain runs from public O*NET files and expert means read off the paper's figures; under the 10 percent match rule the form fixed before any result matches in all four occupation groups (notes of 29 and 30 December 2026 below), and a form chosen afterwards gives the printed bars; mark "expert ratings read off a figure" |
| Date | 28 December 2026 |
| Done by | Claude Opus 5.5, under the census project's improvement protocol |
| Cost | 6.52 dollars at API list prices: 2.93 for the searches, the code and its checks and 3.59 for the second check and this repository |

## 1. Summary
The authors published no code and no data, and the experts' answers to their survey are not public. This repository rebuilds the main result, the share of important skills and abilities that are highly automatable in the four occupation groups most at risk (Figure 5), from the public O*NET 26.2 database and the expert means printed in Figures 1 and 2 of the paper. Three of the four groups match the paper's bars to the first decimal, and the range of the abstract, 18 to 27 percent, comes out again; Construction and Extraction gives 22.2 percent against 23.1 in the paper, so the form fixed before any result misses, and that miss stays on record. A form found after the miss, which keeps only the O*NET codes that are SOC occupations themselves, gives all four bars; by the census rule on forms chosen after a miss, judged on the printed results, the score is 5.

## 2. What the authors published
The working paper only. Searched on 11, 12 and 28 December 2026: the OECD publication page (only the PDF), the OECD.AI programme page linked in the paper (no file for this paper), GitHub repositories (no result for the title or the first author), DataCite (no candidate), Zenodo, Harvard Dataverse and OSF (no result), and two web searches for the authors' staff pages and any posted data (none found). The paper names O*NET 26.2 and prints the expert mean of each of the 98 survey items as a marker in Figures 1 and 2, but not as numbers.

## 3. What was improved
Code (folder `code/`) that runs the whole chain in one command. It reads the expert mean of each survey item off the vector drawing of Figures 1 and 2 (the centre of each mean marker, on the printed axis), flags items as highly automatable (mean of 3.5 or more) or bottlenecks (mean of 1 or less) as in paragraph 22, links the 92 items that have an O*NET importance value to the O*NET 26.2 importance files, and computes for each SOC major group the share of important items (importance strictly above 3) that are highly automatable or bottlenecks. It also computes the degree of automatability of each group (equation 2, Figure 3) as a secondary check.

Tests (folder `test/`) that read the paper's Figure 5 and Figure 3 bars from the PDF's vector drawing and compare them with ours, a set of planted errors, and marked diagnostics run after the result.

## 4. How it was checked
- Main number, four groups at highest risk (Figure 5, light bars), rule: within 4 percent and the same whole number. Production 26.32 against 26.30 (pass); Construction and Extraction 22.22 against 23.08 (fail: within 4 percent, but 22 against 23); Farming, Fishing, and Forestry 20.00 against 19.98 (pass); Transportation and Material Moving 18.52 against 18.51 (pass).
- Form chosen after the miss (only the O*NET-SOC codes ending in .00; nothing else changes): Production 26.32, Construction and Extraction 23.08, Farming, Fishing, and Forestry 20.00, Transportation and Material Moving 18.52, all four pass the same rule; 22 of 22 highly automatable bars and 20 of 22 bottleneck bars pass. It was found by the second check after the miss. The command prints both forms, the frozen one first.
- The abstract's range: our four values give 18 to 27 when the low end is rounded down and the high end up, as the abstract does. Rounded to the nearest whole number, both ours and the paper's own bars give 19 to 26.
- All 22 groups of Figure 5: 17 of 22 highly automatable bars and 16 of 22 bottleneck bars pass the same rule.
- Paragraph 44 names the highly automatable important items of four groups. Ours are the same for three of them. For building and grounds cleaning, we also find information ordering; the paper lists it among that group's bottleneck items, while Figure 2 places it among the highly automatable ones, and our bar agrees with the paper's (13.6 percent).
- Figure 3, degree of automatability: the same four groups come out on top, in the same order, but our values are closer together than the paper's (for example 2.35 against 2.61 for the top group); 7 of 22 pass. This check is secondary.
- Eight planted errors (a wrong importance filter, a wrong cut-off for highly automatable, importance weights instead of a count, a mean of shares instead of one profile per group, a wrong grouping key, ratings joined to the wrong item), and two more planted by the second check (the O*NET level scale in place of the importance scale; the median importance of a group in place of the mean): all were caught. The wrong importance filter (3 or more instead of more than 3) was caught only narrowly: it leaves the four main bars as they are, and one bar fewer of the 22 passes.
- A run from a clean copy gave identical files. The code stops when the paper or the O*NET file is not the one used (sha256 checksums); a changed copy of the paper was stopped.
- A second check by a new agent wrote its own reader of Figures 1 and 2 and its own shares from the paper and the frozen choices before it opened this code. Its 98 item means are the same to four decimals, and its four bars are the same (26.32, 22.22, 20.00, 18.52). It read the Figure 5 targets again from the drawing (26.30, 23.08, 19.98, 18.51).

## 5. What it does not do
It does not use the experts' answers: the means are read off the paper's figures, with a reading precision of about 0.005. It does not rebuild the employment shares of the paper (Figures 6 to 9), which need the EU Labour Force Survey and the Current Population Survey. It does not rebuild the alternative measures of Annexes A and D. In the form fixed before any result, it does not reproduce the Construction and Extraction bar.

## 6. Choices the paper does not state
- How detailed O*NET occupations are combined into a SOC major group. Default, chosen before any result: the mean importance of each item over the O*NET occupations of the group, then the share of the group's important items. Paragraph 44 names one list of important items per group, which suggests one importance profile per group. Two other ways were run only as diagnostics after the result: a mean of shares over occupations (1 of 22 bars pass) and a mean first within each 6-digit SOC code (18 of 22 pass; it matches Construction and Extraction but misses Transportation and Material Moving). In Construction and Extraction several items sit within 0.1 of the importance cut of 3, so one item decides the bar.
- Which O*NET occupations enter. Default, chosen before any result: all 873 codes with importance values, including the codes that O*NET adds below a SOC occupation (ending in .01, .02 and so on). The second check found, after the result, that keeping only the codes ending in .00, which are SOC occupations themselves, gives all four bars (26.32, 23.08, 20.00, 18.52), all 22 highly automatable bars and 20 of 22 bottleneck bars. The paper does not say which codes it used. This form was found after the miss. It changes only which O*NET codes enter and keeps everything else, including the printed results it is judged against. By the census rule on forms chosen after a miss, it carries the score of 5, with the mark "form chosen after the miss"; the frozen miss stays on record. Switch: `OCCUPATIONS = "soc_only"`.
- All O*NET occupations with importance values (873) are used, without employment weights, and O*NET's suppression flags are ignored.
- Two markers of Figure 2 (Information Ordering, Explosive Strength) read at 3.4999. Items within 0.01 of a cut count as at the cut; the flags then equal the items inside the blue boxes of the figures (15 highly automatable, 13 bottlenecks, as the text says). This rule was added after the first run stopped at the item count, before any share was computed.
- "Mathematics" is both an O*NET skill and a knowledge area; the survey item is taken as the skill. The figure label "Provide Consultation and Advice" is matched to the O*NET work activity "Providing Consultation and Advice to Others".
- The full list is in `out/choices.tsv`.

## 7. How to get the data
- O*NET 26.2 Database, February 2022 release, text files, from the O*NET Resource Center: https://www.onetcenter.org/dl_files/database/db_26_2_text.zip (free, Creative Commons Attribution 4.0). Place it as `inputs/raw/db_26_2_text.zip`.
- The working paper PDF, from the OECD publication page (https://doi.org/10.1787/646aad77-en), file https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/12/what-skills-and-abilities-can-automation-technologies-replicate-and-what-does-it-mean-for-workers_262a2818/646aad77-en.pdf. The OECD site may refuse scripts: download it in a browser. Place it as `inputs/paper.pdf`. The code reads Figures 1 and 2 from it at run time, and the tests read Figures 3 and 5.
- The repository holds no data and none of the values read off the paper's figures. `inputs/SOURCES.tsv` gives the checksums of the files used, and the code stops when a file differs. A run writes the expert means read off the figures to `out/item_ratings.tsv` and the bar-by-bar comparison with the paper to `out/checks_detail.txt` on your own machine; git ignores both. Do not publish them.

## 8. How to run it
Python 3.11 with PyMuPDF 1.27 and pandas 2.2. From the folder `improved/`, with the two files in `inputs/`: `python3 code/run_all.py inputs` (writes `out/` and `out/soc_only/`, and prints both forms with their comparison, the frozen one first). Planted errors: `python3 test/planted.py inputs <scratch folder>`. Diagnostics: `python3 test/diagnostics.py inputs <scratch folder>`.

## 9. Files
- `improved/code/`: settings with every switch, the reader of Figures 1 and 2, the O*NET reader, the share and degree computations, the one command.
- `improved/test/`: the reader of the paper's Figure 3 and Figure 5 bars, the order of the Figure 5 groups as read from the rendered figure, the comparison, the planted errors, the diagnostics.
- `improved/out/`: both forms in `main_number.txt`; for the frozen form, and in `soc_only/` for the form chosen after the miss: our Figure 5 and Figure 3 values, the main number, the checks (main number and counts), the planted errors, the diagnostics, the choices.
- `improved/inputs/SOURCES.tsv`: the two inputs, their addresses and checksums.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change.

## Note of 30 December 2026: the mark "form chosen after the miss" dropped

On 30 December 2026 the project lead dropped the mark "form chosen after the miss" for this study. Under the census project's match rule in force since 29 December 2026 (within 10 percent of the printed number, same direction; rules stated earlier in this file are those of their date) the form fixed before the run matches on its own: all four occupation groups lie within 10 percent of the printed bars, the farthest being Construction and Extraction at 22.2 percent against 23.1. The level rests on that form. The form that keeps only the O*NET codes that are standard occupations (all four bars to the printed digits), chosen after the earlier miss, stays on record as a diagnostic. The level, 5 of 6, does not change.
