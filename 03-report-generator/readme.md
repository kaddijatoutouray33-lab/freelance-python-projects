# PDF/Excel Report Generator (Python)

A professional Python tool that automatically generates Excel summaries and PDF reports from CSV files — perfect for freelancers helping businesses automate reporting.

## Features
- Generates Excel summaries of data
- Creates bar charts for numeric columns
- Produces professional PDF reports with tables and charts
- Fully automated from CSV input

## How It Works
Run the script:

```bash
python main.py
```

The tool:

- Loads data from a CSV file (`example_data.csv`)
- Calculates summary statistics for numeric columns
- Creates a bar chart for the first numeric column
- Generates a PDF report containing the summary and chart
- Saves both `summary.xlsx` and `report.pdf` in the project folder

### Process Explained

1. **Load CSV data** – The script reads your data into a pandas DataFrame.
2. **Generate summary** – Calculates basic statistics for numeric columns.
3. **Create chart** – Produces a bar chart for visualization.
4. **Save Excel summary** – Saves summary statistics to `summary.xlsx`.
5. **Generate PDF** – Combines summary and chart into `report.pdf`.

## Tech Used

* Python
* Pandas
* Matplotlib
* OpenPyXL
* FPDF

## Perfect For Freelancing

Clients frequently request this type of tool on:

* Contra
* Upwork
* Fiverr

Use it to:

* Automate report generation
* Create visual dashboards
* Prepare professional PDFs and Excel reports
* Save time on repetitive reporting tasks
