# Worlds Largest Banks

This project demonstrates an ETL (Extract, Transform, Load) workflow for information
about the world's largest banks. It extracts market capitalization data from a
snapshot of Wikipedia, converts USD values using exchange rates from a CSV file,
and stores the transformed data in both CSV and SQLite formats.

## Pipeline

1. **Extract**: Reads the first table from an archived Wikipedia page.
2. **Transform**: Converts market capitalization from USD to EUR, GBP, and INR.
3. **Load**: Writes the resulting records to `output.csv` and the
   `Largest_banks` table in `Banks.db`.
4. **Log**: Appends each ETL stage and timestamp to `code_log.txt`.

## Repository files

| File | Purpose |
| --- | --- |
| `banks_project.py` | Runs the complete ETL process and example SQL queries |
| `Banks.db` | SQLite database containing the `Largest_banks` table |
| `output.csv` | Processed bank market capitalization data |
| `exchange_rate.csv` | Exchange rates used to convert USD values |
| `code_log.txt` | Execution timestamps and pipeline status messages |
| `README.md` | Project documentation |

## Output schema

The `Largest_banks` table and `output.csv` contain:

- `Name`: Bank name
- `MC_USD_Billion`: Market capitalization in USD billions
- `MC_EUR_Billion`: Market capitalization in EUR billions
- `MC_GBP_Billion`: Market capitalization in GBP billions
- `MC_INR_Billion`: Market capitalization in INR billions

The current dataset contains 10 banks.

## Requirements

- Python 3
- `requests`
- `beautifulsoup4`
- `lxml`
- `pandas`
- `numpy`

Install the dependencies with:

```bash
pip install requests beautifulsoup4 lxml pandas numpy
```

## Run

From the repository root, run:

```bash
python banks_project.py
```

The script requires network access to the archived Wikipedia URL and rewrites
`output.csv`, `Banks.db`, and `code_log.txt`.
