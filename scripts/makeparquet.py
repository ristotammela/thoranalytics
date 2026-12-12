"""Convert a THOR CSV file to Parquet."""

import argparse
from pathlib import Path

import pandas as pd


def convert_csv_to_parquet(input_csv: Path, output_parquet: Path) -> None:
    input_path = input_csv.expanduser().resolve()
    output_path = output_parquet.expanduser().resolve()
    if input_path == output_path:
        raise ValueError("Input CSV and output Parquet must be different files")
    if not input_path.is_file():
        raise FileNotFoundError(f"Input CSV not found: {input_path}")

    df = pd.read_csv(input_path, low_memory=False)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Saved {len(df):,} rows to {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Source CSV path")
    parser.add_argument("--output", type=Path, required=True, help="Output Parquet path")
    args = parser.parse_args()
    convert_csv_to_parquet(args.input, args.output)


if __name__ == "__main__":
    main()
