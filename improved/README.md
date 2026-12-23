# Emerging Divides in the Transition to Artificial Intelligence: code for the adoption rates

Python code, written from the paper, for "Emerging divides in the transition to artificial intelligence" (Sandrine Kergroach and
Julien Héritier, OECD Regional Development Papers No. 147, 2025, https://doi.org/10.1787/7376c776-en). The authors published no code or data.

**Result.** The paper says that 13.5 percent of firms in the European Union and 13.9 percent in the OECD area used AI in 2024.
Averaged from the published country shares, with a rule for the OECD that the paper does not state, this code gives **13.48** and **14.00** (13.93 with Korea at the year the paper uses).
The survey answers behind the country shares are private: nothing here checks them. Read [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md) first.

## Scripts (folder `code/`)
| script | what it does | result |
|---|---|---|
| `00_fetch.py` | downloads the seven public files into `inputs/` and compares their sha256 with `inputs/SOURCES.tsv` | `inputs/` |
| `01_main_output.py` | the two shares of 2024, computed and looked up side by side; test of the averaging rules | `out/main_output.tsv`, `out/oecd_2024_countries.tsv`, `checks/rules_against_agency_cells.tsv` |
| `02_text_numbers.py` | 53 other numbers of the text, each marked computed or looked up | `out/text_numbers.tsv` |
| `03_figure4.py` | Figure 4: quartiles, whiskers and means by place, sector and firm size, against the drawing | `out/figure4.tsv`, `checks/figure4_variants.tsv` |
| `04_read_figures.py` | reads the drawn values of Figures 2, 3 and 4 from the paper's PDF (only to repeat the reading) | `checks/figure_readings.tsv` |
| `05_figures_2_3.py` | Figure 2 against the drawing; the points of Figure 3 | `checks/figure2.tsv`, `out/figure3_points.tsv` |
| `06_second_check.py` | second check: published averages removed, EU share by size class, the table of 7 May 2025, Figure 3 against the drawing, Bratislava in Figure 4 | `out/second_check.tsv`, `checks/figure3.tsv` |

`out/choices.tsv` lists every choice the paper leaves open, with the result of the other choice. `out/checks.txt` collects the checks.

## Run
Python 3.11 with numpy 1.26 and openpyxl 3.1 (PyMuPDF 1.27 only for script 04). About one minute.

    python3 code/00_fetch.py
    python3 code/01_main_output.py
    python3 code/02_text_numbers.py
    python3 code/03_figure4.py
    python3 code/05_figures_2_3.py
    python3 code/06_second_check.py

## Inputs
All public, no sign-in. `inputs/SOURCES.tsv` gives the address, the day of the download, the version and the sha256 of each file.
Eurostat and the OECD revise these tables, so a later download can differ. The OECD table is the copy the Internet Archive made on
16 July 2025, ten weeks after the authors read it (7 May 2025), with the same query the paper prints.

Sources of the values shown in the results: Eurostat (isoc_eb_ai, isoc_eb_ain2, isoc_r_eb_ain2 and the reference population of the survey) and OECD,
ICT Access and Usage by Businesses database. The averages, gaps and quartiles are our calculations; Eurostat and the OECD are not responsible for them.
