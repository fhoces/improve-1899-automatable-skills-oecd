"""Every open choice of the build, as a named switch, with its place in the paper.
Lassebie and Quintini (2022), OECD Social, Employment and Migration Working Paper No. 282."""

# The two inputs, with their public addresses and the checksums of the files used (inputs/SOURCES.tsv).
PAPER_URL = ("https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/12/"
             "what-skills-and-abilities-can-automation-technologies-replicate-and-what-does-it-mean-for-workers_262a2818/646aad77-en.pdf")
PAPER_SHA256 = "4a8b1a05cbba659dae537ee25d0b7b393b39667e15492f06ce2653c123486c7a"
ONET_URL = "https://www.onetcenter.org/dl_files/database/db_26_2_text.zip"
ONET_SHA256 = "98fdbafc393df18f592401d7ce7bdfea3cba983ea46ed3988bc1553a0149f5af"

# Release of O*NET named by the paper (Box 1, PDF page 22).
ONET_ZIP_MEMBER_DIR = "db_26_2_text"
ONET_FILES = ["Skills.txt", "Abilities.txt", "Work Activities.txt", "Knowledge.txt"]
ONET_SCALE = "IM"  # importance, 1 to 5 (paragraph 24)

# Pages of the PDF (1-based) that hold the expert means per item (Figures 1 and 2).
RATING_PAGES = [28, 29]

# Wording differences between a figure label and the O*NET element name (our crosswalk).
ALIASES = {"provide consultation and advice": "providing consultation and advice to others"}

# Items without an O*NET importance are excluded (paragraph 25); the count must come out as below.
EXPECTED_MATCHED_ITEMS = 92
EXPECTED_SURVEY_ITEMS = 98          # paragraph 18
EXPECTED_HIGH_ITEMS = 15            # paragraph 29, "the last 15 variables in Figure 2"
EXPECTED_BOTTLENECK_ITEMS = 13      # paragraph 29, "the first 13 variables in Figure 1"

HIGH_CUT = 3.5          # paragraph 22: mean >= 3.5 is highly automatable
BOTTLENECK_CUT = 1.0    # paragraph 22: mean <= 1 is a bottleneck
IMPORTANT_ABOVE = 3.0   # Figure 5 note: importance strictly higher than three
IMPORTANT_STRICT = True

# Which O*NET-SOC codes enter: "all" (frozen: every code with importance values, 873) or "soc_only" (only the codes
# ending in .00, which are SOC occupations themselves; the form chosen after the miss, found by the second check). run_all.py runs both.
OCCUPATIONS = "all"

# SOC major group = first two digits of the O*NET-SOC code (Figure 5, "SOC 2 digits").
GROUP_DIGITS = 2

# The collapse of detailed occupations to a SOC major group is not printed (Figure 5 note).
# "mean_importance" (primary, frozen), "mean_share", "soc6_then_mean" (diagnostics only).
COLLAPSE = "mean_importance"

# Share of important items: a count of items (paragraph 27, Figure 5 note), not importance-weighted.
SHARE_WEIGHTED = False

# The four groups at highest risk (paragraph 39).
AT_RISK_GROUPS = ["47", "45", "51", "53"]

# Reading precision of a marker on Figures 1 and 2 is about 0.005: a marker within this distance of a cut counts
# as at the cut (added after the first run stopped at the item count, before any share was computed). Flags must equal the blue boxes of the figures.
READ_TOLERANCE = 0.01
