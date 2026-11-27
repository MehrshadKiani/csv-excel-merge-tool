import sys
import pandas as pd
from pathlib import Path

# ---------- Settings (change these only) ----------
DATA_FOLDER = "data"
OUTPUT_FILE = "output.xlsx"
TEXT_COLUMNS = ["name", "city"]          # columns to strip extra spaces from
DUPLICATE_COLUMNS = ["name", "price", "city"]  # columns used to detect duplicates
# --------------------------------------------------


def read_file(file):
    """Read one CSV or Excel file. Return a DataFrame, or None if it fails."""
    try:
        if file.suffix.lower() == ".csv":
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
        df["source_file"] = file.name
        print(f"Read: {file.name} ({len(df)} rows)")
        return df
    except Exception as error:
        print(f"Skipped: {file.name} (could not read: {error})")
        return None


def main():
    data_folder = Path(DATA_FOLDER)

    # Error 1: folder does not exist
    if not data_folder.exists():
        print(f"Error: folder '{DATA_FOLDER}' not found.")
        sys.exit(1)

    # Collect CSV and Excel files
    files = [
        f for f in data_folder.iterdir()
        if f.suffix.lower() in (".csv", ".xlsx")
    ]

    # Error 2: no files inside the folder
    if not files:
        print(f"Error: no CSV or Excel files found in '{DATA_FOLDER}'.")
        sys.exit(1)

    frames = []
    for file in files:
        df = read_file(file)
        if df is not None:
            frames.append(df)

    # Error 3: all files failed to read
    if not frames:
        print("Error: none of the files could be read.")
        sys.exit(1)

    # Merge
    merged = pd.concat(frames, ignore_index=True)
    print(f"Rows after merge: {len(merged)}")

    # Clean extra spaces (only for columns that exist)
    for col in TEXT_COLUMNS:
        if col in merged.columns:
            merged[col] = merged[col].astype(str).str.strip()

    # Remove empty and duplicate rows
    merged = merged.dropna(how="all")
    existing = [c for c in DUPLICATE_COLUMNS if c in merged.columns]
    merged = merged.drop_duplicates(subset=existing)
    print(f"Rows after cleaning: {len(merged)}")

    # Save
    try:
        merged.to_excel(OUTPUT_FILE, index=False)
        print(f"Saved: {OUTPUT_FILE}")
    except PermissionError:
        print(f"Error: close '{OUTPUT_FILE}' in Excel and run again.")
        sys.exit(1)


if __name__ == "__main__":
    main()