# Markdown Table Generator

Convert CSV data to beautifully formatted markdown tables.

## Usage

```bash
# From CSV file
python3 mdtable.py data.csv

# From stdin
echo -e "Name,Age,City\nJohn,25,NYC\nJane,30,LA" | python3 mdtable.py

# With alignment
python3 mdtable.py data.csv --align center

# Without headers
python3 mdtable.py data.csv --no-headers
```

## Example

Input:
```
Name,Age,City
John,25,New York
Jane,30,Los Angeles
```

Output:
```
| Name | Age | City        |
| ---- | --- | ----------- |
| John | 25  | New York    |
| Jane | 30  | Los Angeles |
```

## Options

- `--align`: Set column alignment (left, center, right)
- `--no-headers`: Treat first row as data, not headers

## Requirements

- Python 3.x
