import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF

# Load data
df = pd.read_csv('example_data.csv')  # Replace with your CSV file

# Generate summary statistics
summary = df.describe()

# Save Excel summary
summary.to_excel('summary.xlsx', index=True)

# Create a simple bar chart for the first numeric column
numeric_cols = df.select_dtypes(include='number').columns
if len(numeric_cols) > 0:
    plt.figure(figsize=(6,4))
    df[numeric_cols[0]].plot(kind='bar')
    plt.title(f'{numeric_cols[0]} Chart')
    plt.tight_layout()
    plt.savefig('chart.png')
    plt.close()

# Generate PDF report
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(0, 10, "Automated Report", ln=True, align='C')
pdf.ln(10)

# Add summary table to PDF
for i in range(summary.shape[0]):
    row = summary.iloc[i]
    row_text = ', '.join([f'{col}: {row[col]:.2f}' for col in summary.columns])
    pdf.cell(0, 8, txt=row_text, ln=True)

# Add chart image
pdf.image("chart.png", x=10, y=None, w=pdf.w - 20)

pdf.output("report.pdf")

print("✅ PDF and Excel report generated successfully!")
