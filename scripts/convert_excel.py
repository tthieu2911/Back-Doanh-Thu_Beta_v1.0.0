"""Example CLI demonstrating simple Excel conversion using excel_utils.

Usage (after installing dependencies):
    python scripts/convert_excel.py input.xlsx output.xlsx
"""
import argparse
from pathlib import Path

from excel_utils import read_excel, write_excel


def main():
    p = argparse.ArgumentParser(description="Convert first sheet of an Excel file to another file")
    p.add_argument("src", help="Source Excel file")
    p.add_argument("dst", help="Destination Excel file")
    args = p.parse_args()

    src = Path(args.src)
    dst = Path(args.dst)

    print(f"Reading {src}...")
    df = read_excel(src)
    print(f"Writing {dst}...")
    write_excel(df, dst)
    print("Done")


if __name__ == "__main__":
    main()
