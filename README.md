# CSV Cleaner

![Before and after](csv_cleaner_before_after.png)

A simple Python tool that turns a messy spreadsheet into a clean one in one command.

## What it fixes
- Messy column names (`  First Name ` → `first_name`)
- Extra spaces in cells
- Blank rows
- Duplicate rows (even with different capitalization)
- Name and city capitalization (`AURORA` → `Aurora`)
- Phone numbers in any format → `(555) 123-4567`
- Emails → lowercase

## How to use
Needs Python 3, no extra installs.

```
python csv_cleaner.py messy_data.csv
```

The cleaned file is saved as `messy_data_cleaned.csv`. To pick the name yourself:

```
python csv_cleaner.py messy_data.csv -o cleaned.csv
```

## Example
**Before:** 8 rows with blanks, duplicates, and mixed formatting
**After:** 4 clean, consistent rows

```
Rows read:          8
Blank rows removed: 2
Duplicates removed: 2
Rows saved:         4
```

Need something similar for your own data? Feel free to reach out.
