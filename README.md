# نظام الفواتير بالبايثون

سكربت بسيط بالبايثون يقرأ الأصناف من ملف CSV ويطلع فاتورة بالضريبة في ملف نصي.

A small Python script that reads items from a CSV file and writes an invoice, with 14% tax, to a text file.

## What it does

`invoice.py` reads `items.csv` from the same folder as the script, multiplies each item's quantity by its price, adds everything up, applies 14% tax, prints a one-line summary, and writes an invoice file named `invoice_<date>.txt` (for example `invoice_2026-12-20.txt`) next to the script.

Each run creates a new invoice file for the current date. Running it again on the same day overwrites that day's file.

new line 

## Requirements

- Python 3 (any recent 3.x version)
- Standard library only. Nothing to install: the script uses `csv`, `datetime` and `pathlib`.

## File structure

```
python-invoicing-system/
├── invoice.py           # the program
├── items.csv            # the input data
├── example_invoice.txt  # a real invoice produced by running the script on items.csv
├── README.md
└── .gitignore
```

## How to run it

Put `invoice.py` and `items.csv` in the same folder, then from that folder:

```bash
python3 invoice.py
```

On Windows, `python invoice.py` works the same way.

The script prints the totals, then the full path of the invoice file it wrote, then the file name:

```
الإجمالي: 571.00  الضريبة: 79.94  الكلي: 650.94
/home/user/python-invoicing-system/invoice_2026-12-20.txt
اتكتبت: invoice_2026-12-20.txt
```

## What items.csv must contain

A header row with exactly these three column names, then one row per item:

```csv
name,quantity,price
قلم جاف,10,12.50
كشكول 60 ورقة,5,30.00
ممحاة,20,4.00
مسطرة 30 سم,3,15.00
علبة ألوان,2,85.50
```

- `name` — the item name, as text (Arabic works; the file is read as UTF-8).
- `quantity` — a whole number.
- `price` — the unit price, a number with a dot as the decimal separator.

The file must be saved as UTF-8 so Arabic names come out correctly. Rows with a missing or non-numeric quantity or price will stop the script with an error.

## Sample of the output

Running the script on the `items.csv` in this repo produces `example_invoice.txt`, and it looks like this:

```
فاتورة 2026-12-20

قلم جاف × 10 = 125.00
كشكول 60 ورقة × 5 = 150.00
ممحاة × 20 = 80.00
مسطرة 30 سم × 3 = 45.00
علبة ألوان × 2 = 171.00

الإجمالي: 571.00
الضريبة: 79.94
الإجمالي الكلي: 650.94
```

The first line is the date the invoice was created, followed by one line per item (`name × quantity = line total`), then the subtotal, the tax, and the grand total.

## How the totals and the 14% tax are calculated

For every row, the line total is:

```
line total = quantity × price
```

The subtotal is the sum of all the line totals:

```
subtotal = 125.00 + 150.00 + 80.00 + 45.00 + 171.00 = 571.00
```

The tax is 14% of the subtotal:

```
tax = subtotal × 0.14 = 571.00 × 0.14 = 79.94
```

And the grand total is the subtotal plus the tax:

```
grand total = subtotal + tax = 571.00 + 79.94 = 650.94
```

All amounts are shown with two decimal places.

## Next steps

Two ideas for taking this further:

1. **Multiple invoices** — keep a folder of CSV files (one per customer or per month) and generate an invoice for each of them in a single run, instead of one fixed `items.csv`.
2. **Export to Excel** — write the invoice as an `.xlsx` file instead of plain text, using a library such as `openpyxl`, so the numbers can be reused in a spreadsheet.
