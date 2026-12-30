# Improvement report: Emerging Divides in the Transition to Artificial Intelligence

| | |
|---|---|
| Study | Emerging Divides in the Transition to Artificial Intelligence |
| Authors | Sandrine Kergroach and Julien Héritier, 2025 |
| Version used | OECD Regional Development Papers No. 147 (June 2025), https://doi.org/10.1787/7376c776-en. Page numbers below are those of the PDF file (the printed number plus one) |
| Census score before | 2 of 6: code and data not published; the paper tabulates public statistics of Eurostat and the OECD |
| Census score after | 6 of 6: our code computes both main numbers from public tables, within 4 percent; marks "our code" and "country shares as published by the agencies" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (claude-opus-5-6), under the census project's improvement protocol |
| Cost | 5.22 dollars at API list prices: 2.69 for the searches, the code and its checks and 2.53 for the second check and this repository |

## 1. Summary
The authors published no code and no data file. This work adds code that computes the paper's two main numbers and its Figure 4 from public tables.
The EU share comes out at 13.48 percent (paper: 13.5) and the OECD share at 14.00 percent (paper: 13.9), both within 4 percent.
The survey answers of the firms are private, so the code starts from the published share of each country.

## 2. What the authors published
The paper only. It names its tables and prints the address of its OECD query. Places searched:
- 22 December 2026: the publisher's page, opened in a browser (it offers only the paper); OSF, Hugging Face, Crossref (nothing).
- 23 December 2026: DataCite, which covers Harvard Dataverse, openICPSR, Zenodo and Dryad (no candidate); Zenodo (nothing); GitHub by title,
  by table code, the account in the first author's name (no public repository) and the 6 repositories of the OECD centre that
  published the paper (none on this subject).

## 3. What was improved
- **The two main numbers** (`improved/code/01_main_output.py`). EU: country shares weighted by the number of firms, from a Eurostat workbook the paper
  does not mention. OECD: the plain mean over member countries of the newest value in 2024 or the three years before.
- **The OECD rule is inferred. The paper does not state it.** The paper says only that the agencies compute ratios and make no estimates for missing
  data (page 11). The rule was found by trying windows of 0 to 4 years on the OECD's own average cells.
- **Figure 4, the authors' own calculation** (`improved/code/03_figure4.py`): medians, quartiles, whiskers and means for countries, regions, sectors and firm sizes.
- **53 other numbers of the text, and Figures 2 and 3** (`improved/code/02_text_numbers.py`, `05_figures_2_3.py` and `06_second_check.py`).

## 4. How it was checked
Two agents of the census project ran the checks on 23 December 2026: the one that wrote the code, and a second one in a fresh copy with new downloads.
The second run gave identical files.

| check | result |
|---|---|
| EU 2024, computed | 13.48 against 13.5 |
| the same from three size classes in each country | 13.48 |
| the same with the country shares Eurostat showed on 7 May 2025, the day the authors read them | 13.48 (27 of 27 shares unchanged since) |
| OECD 2024, computed on the table archived 16 July 2025 | 14.00 against 13.9 |
| the same with Korea at 2022, the year the paper uses for Korea | 13.93 against 13.9 |
| the same on the table as served on 23 December 2026 | 14.28 against 13.9 (Korea 2024 and Japan 2023 were added) |
| the agencies' own averages removed, or replaced by a false value | both computed shares unchanged |
| EU rule against Eurostat's own EU cells, four years and four size groups | 16 of 16 within 0.05 points |
| OECD rule against the OECD's own average cells | 69 of 69 (archived) and 83 of 83 (December 2026), equal to six decimals |
| Figure 2, values against the drawing | 60 of 60 within 0.05 points |
| Figure 3, values against the drawing | 53 of 56 within 0.05 points |
| Figure 4, countries and firm sizes | 31 of 36 within 0.15 points, largest gap 2.45 |
| Figure 4, regions and sectors, EU only as the note says | 30 of 72 within 0.15 points |
| Figure 4, regions and sectors, with the regions of Norway | 61 of 72 within 0.15 points, largest gap 6.87 |
| the same, with Bratislava not counted as a capital region | 71 of 72 within 0.15 points, largest gap 0.31 |
| other numbers of the text, computed | 13 of 24 agree |
| other numbers of the text, looked up | 25 of 29 agree |

The 4 percent rule can fail here. The plain mean of the EU countries gives 14.28 and the plain mean of the OECD countries with a 2024 value
gives 15.18. Both miss.

Checks that fell short:
- **The country gap in 2021.** The text gives a range of 2 to 16 percent, a gap of 14 points (pages 7 and 15). Figure 3, on page 15, draws Denmark at
  23.9 percent in 2021, and the OECD table has 23.89. Finland, the second highest, is at 15.8. With Denmark the gap is 22.5 points among EU countries
  and 21.3 among OECD countries. For 2024 we get 24.5 and 23.2 points (paper: 24). On these figures the gap between countries widened by about 2 points,
  not 10. The paper notes a break in the series in 2021 for most countries.
- **Large firms in the OECD area.** 40.0 percent against 39 (page 21). With Korea at 2022 it is 39.1.
- **Figure 3.** Croatia, Latvia and Slovenia are drawn at 4.5, 2.1 and 2.1 percent for 2021. The table has 8.7, 3.7 and 11.7. The drawn values are close to
  the table's values for 2020 (4.5, 2.1 and 2.2).
- **Figure 4, six values not explained.** Large firms in 2024: lower quartile 31.2 against 29.1 drawn, upper quartile 50.8 against 53.3, mean 41.15 against 40.95.
  Small and medium firms: upper quartile 10.8 against 10.2 in 2023 and 19.8 against 20.0 in 2024. All regions: upper quartile 10.7 against 10.4 in 2023.
  No cause was found.
- **Numbers of the text.** Of the 11 computed numbers that disagree, 9 are country ranges and gaps, each tested for the EU and for the OECD area because the paper
  names both; the other 2 are for large firms. The 4 looked-up ones are Finland's share in information and communication (66.4 against "more than
  two-thirds") and three regions of Austria (21.6 to 21.8 against "around 21%").

## 5. What it does not do
- It does not check the use of AI by firms. The survey answers are held by the national statistical offices.
- The two shares also stand ready-made in the agencies' tables, as 13.48 and 14.00. The code does not use those cells; it prints them beside the computed ones.
  Because the rules reproduce the agencies' cells, the match with the paper checks the step from countries to the area, and nothing before it.
- It gives no number for the United States for 2024. The paper's only one (8.3 percent, page 14) is quoted from the Census Bureau. The OECD average uses a US
  value of 2021 (5.65 percent).
- Figure 5 (its colours need the Regional Innovation Scoreboard) and Figures 6 to 8 (their vertical axis is a sketch, not data) were not redrawn.

## 6. Choices the paper does not state
Details, with the result of each other choice, are in `improved/out/choices.tsv`.

Made without looking at the paper's numbers:
- **How the OECD average is formed.** Inferred from the OECD's own average cells. Values of 2024 only would give 15.18.
- **Which state of the OECD table.** The archived copy of 16 July 2025, the nearest public one to 7 May 2025. The table of December 2026 gives 14.28.
- **Belgium's number of firms** is blank in Eurostat's workbook. It is the EU total minus the other 26 countries. Without Belgium the EU share is 13.27.
- **Quartiles.** The exclusive rule, the default of box charts in Excel.

Made after seeing the paper's numbers:
- **Korea.** The archived copy has a 2023 value; the paper uses 2022. We noticed this after the first run gave 14.00. The reported number stays 14.00, and
  13.93 is shown beside it. Korea's 2023 value is also left out of the 2023 box of Figure 4: the mean is 8.10 without it and 8.87 with it (drawn: 8.07).
- **Regions of Norway in Figure 4.** The note says EU regions. With EU regions only, 30 of 72 values fit; with Norway, 61. Box 3 of the paper names
  two regions of Norway among its examples (pages 17 and 18).
- **Bratislava in Figure 4.** It holds the capital of Slovakia. Counted as a capital region, 14 of 24 values fit; not counted as one, 24 of 24.

## 7. How to get the data
All inputs are public and need no sign-in. `improved/code/00_fetch.py` downloads them and compares each file with the checksum in `improved/inputs/SOURCES.tsv`.
The repository holds none of these tables. The result files show some values of single countries and regions, with their source.
- Eurostat, tables isoc_eb_ai (updated 15 June 2026), isoc_eb_ain2 and isoc_r_eb_ain2 (both updated 10 December 2026), downloaded 23 December 2026.
- Eurostat, "Metadata reference population ENT survey 2009-2025", modified 11 December 2025. Eurostat warns there that the counts show relative size. Here they serve only as weights.
- OECD, ICT Access and Usage by Businesses, version 1.0: the Internet Archive's copy of 16 July 2025, and the live table of 23 December 2026.
- For one check, the Internet Archive's copy of Eurostat's country shares of 7 May 2025.

The agencies revise the live tables. When a checksum differs, the script says so and the results can differ too.

## 8. How to run it
Python 3.11, numpy 1.26, openpyxl 3.1. From the folder `improved/`, about one minute:

    python3 code/00_fetch.py
    python3 code/01_main_output.py
    python3 code/02_text_numbers.py
    python3 code/03_figure4.py
    python3 code/05_figures_2_3.py
    python3 code/06_second_check.py

`python3 code/04_read_figures.py <paper.pdf>` repeats the reading of the figures. It needs the paper and PyMuPDF. Its result is in `improved/checks/figure_readings.tsv`.

## 9. Files
- `improved/code/`: the scripts.
- `improved/out/`: results, choices and the list of checks.
- `improved/checks/`: the averaging rules against the agencies' cells, readings of the figures, comparisons with the drawings.
- `improved/inputs/SOURCES.tsv`: address, date, version and sha256 of each input.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 6 of 6, does not change.
