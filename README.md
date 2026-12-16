# Online Retail II Data Cleaning

A small pandas workflow for inspecting and cleaning the `online_retail_II.xlsx` dataset.

## Requirements

- Python 3.9 or newer
- pandas
- openpyxl (the Excel reader used by pandas)

Install the dependencies with:

```bash
python -m pip install pandas openpyxl
```

Place `online_retail_II.xlsx` in the project folder, or update the path in the script.

## Cleaning steps

The workflow loads the workbook and previews its structure, then:

- Fills missing `Customer ID` values with `Unknown` while keeping the column's string type.
- Removes rows with no `Description`.
- Converts negative `Quantity` values to positive values using their absolute value.
- Removes a leading `C` from `Invoice` values (commonly used to mark cancellations).
- Removes alphabetic characters from `StockCode`.
- Replaces zero `Price` values with the mean of the nonzero prices.
