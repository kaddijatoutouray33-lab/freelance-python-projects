# Data Cleaning Automation Tool (Python)

A professional Python tool that automatically cleans CSV and Excel files — perfect for freelancers helping businesses organize data.

## Features
- Removes duplicate rows
- Strips extra spaces
- Converts text to proper formatting (Title Case)
- Fills missing values
- Saves a cleaned version in seconds
- Works with `.csv` or `.xlsx` files

## How It Works
Run the script:

```bash
python main.py
```

It processes:

* `example.csv`
* Outputs `cleaned_example.csv`

### Process Explained

1. **Load the file** – The script accepts `.csv` or `.xlsx` files.
2. **Remove duplicates** – Duplicate rows are automatically deleted.
3. **Strip extra spaces** – Any leading or trailing spaces are removed from all cells.
4. **Standardize text** – Text columns are converted to Title Case for consistency.
5. **Fill missing values** – Any empty cells are replaced with `"N/A"`.
6. **Save the cleaned file** – The output file is saved in the same folder as `cleaned_example.csv`.

## Tech Used

* Python
* Pandas

## Perfect For Freelancing

Clients frequently request this type of tool on:

* Contra
* Upwork
* Fiverr

Use it to:

* Clean messy data
* Organize spreadsheets
* Automate repetitive tasks
* Prepare files for reports