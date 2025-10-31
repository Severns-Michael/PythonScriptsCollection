import csv
from pathlib import Path

INPUT_FILE = "input.csv"
OUTPUT_FILE = "output_clean.csv"

def clean_csv(input_path: str, output_path: str):
    with open(input_path, newline="", encoding="utf-8") as f_in, \
         open(output_path, "w", newline="", encoding="utf-8") as f_out:

        reader = csv.DictReader(f_in)
        fieldnames = reader.fieldnames
        writer = csv.DictWriter(f_out, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            if all(v.strip() == "" for v in row.values()):
                continue
            writer.writerow(row)

    print(f"Cleaned CSV written to {output_path}")

if __name__ == "__main__":
    if not Path(INPUT_FILE).exists():
        print(f" Put an {INPUT_FILE} file in this folder first.")
    else:
        clean_csv(INPUT_FILE, OUTPUT_FILE)