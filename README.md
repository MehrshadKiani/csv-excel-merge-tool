# CSV/Excel Merge & Clean Tool

A Python script that merges multiple CSV and Excel files into one clean Excel file.

## What it does

- Reads all `.csv` and `.xlsx` files from a folder
- Removes extra spaces from text columns
- Removes empty and duplicate rows
- Adds a `source_file` column showing where each row came from
- Saves the result as `output.xlsx`
- Shows clear error messages instead of crashing

## Requirements

- Python 3.9+
- pandas
- openpyxl

## How to use

1. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

2. Put your CSV/Excel files in the `data` folder (the files there are samples, replace them with your own).
3. Run:

   ```
   python merge.py
   ```

4. Open `output.xlsx`.

## Settings

You can change the folder name, output file name, and the columns used
for cleaning at the top of `merge.py`.