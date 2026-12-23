# Improvement of "Emerging Divides in the Transition to Artificial Intelligence" (Kergroach and Héritier)

OECD Regional Development Papers No. 147, June 2025.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper
by the census project, that computes the shares of firms using AI in the European Union and in the OECD area in 2024 from public country tables,
and the spread of adoption shown in the paper's Figure 4. Everything is in `improved/`. It holds none of the authors' materials and no input tables.
It is not an OECD or Eurostat product.

## Where to get the original materials

- **The paper**: https://doi.org/10.1787/7376c776-en. The authors published no code and no data file for it. Section 2 of the report lists the
  places searched.
- **Eurostat tables** (public): https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai, and the same address with `isoc_eb_ain2` and
  `isoc_r_eb_ain2`. Reuse is allowed when the source is named.
- **Number of firms behind the survey** (public, Eurostat): the workbook "Metadata reference population ENT survey 2009-2025". The direct address is in
  `improved/inputs/SOURCES.tsv`.
- **OECD, ICT Access and Usage by Businesses** (public): the query and its copy of 16 July 2025 at the Internet Archive are in
  `improved/inputs/SOURCES.tsv`. Reuse is allowed when the source is named.
- **Survey answers of the firms**: private, held by the national statistical offices.

## Running

Python 3.11 with numpy and openpyxl. From `improved/`, about one minute:

    python3 code/00_fetch.py              # downloads the public tables and compares their checksums
    python3 code/01_main_output.py        # the two main numbers
    python3 code/02_text_numbers.py       # other numbers of the text
    python3 code/03_figure4.py            # Figure 4
    python3 code/05_figures_2_3.py        # Figures 2 and 3
    python3 code/06_second_check.py       # the second check

More on each script is in `improved/README.md`.
