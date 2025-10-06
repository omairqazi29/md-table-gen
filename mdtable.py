#!/usr/bin/env python3
import sys
import csv
import argparse


def generate_markdown_table(data, headers=None, alignment=None):
    """Generate a markdown table from data."""
    if not data:
        return ""

    # Use first row as headers if not provided
    if headers is None:
        headers = data[0]
        data = data[1:]

    # Calculate column widths
    col_widths = [len(str(h)) for h in headers]
    for row in data:
        for i, cell in enumerate(row):
            if i < len(col_widths):
                col_widths[i] = max(col_widths[i], len(str(cell)))

    # Generate table
    result = []

    # Header row
    header_row = "| " + " | ".join(str(h).ljust(w) for h, w in zip(headers, col_widths)) + " |"
    result.append(header_row)

    # Separator row
    separators = []
    for i, w in enumerate(col_widths):
        if alignment and i < len(alignment):
            if alignment[i] == 'left':
                sep = ':' + '-' * (w - 1)
            elif alignment[i] == 'right':
                sep = '-' * (w - 1) + ':'
            elif alignment[i] == 'center':
                sep = ':' + '-' * (w - 2) + ':'
            else:
                sep = '-' * w
        else:
            sep = '-' * w
        separators.append(sep)

    separator_row = "| " + " | ".join(separators) + " |"
    result.append(separator_row)

    # Data rows
    for row in data:
        padded_row = [str(cell).ljust(w) for cell, w in zip(row, col_widths)]
        result.append("| " + " | ".join(padded_row) + " |")

    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(
        description='Generate markdown tables from CSV input'
    )
    parser.add_argument(
        'file',
        nargs='?',
        help='CSV file to convert (reads from stdin if not provided)'
    )
    parser.add_argument(
        '--align',
        choices=['left', 'center', 'right'],
        help='Column alignment'
    )
    parser.add_argument(
        '--no-headers',
        action='store_true',
        help='CSV has no header row'
    )

    args = parser.parse_args()

    # Read CSV data
    if args.file:
        with open(args.file, 'r') as f:
            reader = csv.reader(f)
            data = list(reader)
    else:
        reader = csv.reader(sys.stdin)
        data = list(reader)

    if not data:
        print("Error: No data provided", file=sys.stderr)
        sys.exit(1)

    # Set alignment if specified
    alignment = None
    if args.align:
        alignment = [args.align] * len(data[0])

    # Generate headers
    headers = None
    if args.no_headers:
        headers = [f"Column {i+1}" for i in range(len(data[0]))]

    # Generate and print table
    table = generate_markdown_table(data, headers=headers, alignment=alignment)
    print(table)


if __name__ == '__main__':
    main()
