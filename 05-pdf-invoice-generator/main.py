from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_invoice(client_name, items, prices, output_file):
    c = canvas.Canvas(output_file, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 80, "INVOICE")

    # Client name
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 120, f"Bill To: {client_name}")

    # Date
    today = datetime.now().strftime("%Y-%m-%d")
    c.drawString(50, height - 140, f"Date: {today}")

    # Table header
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 180, "Item")
    c.drawString(300, height - 180, "Price")
    c.line(50, height - 185, 550, height - 185)

    # Items list
    y = height - 210
    total = 0
    c.setFont("Helvetica", 12)
    for item, price in zip(items, prices):
        c.drawString(50, y, item)
        c.drawString(300, y, f"${price:.2f}")
        y -= 25
        total += price

    # Total
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y - 20, f"Total: ${total:.2f}")

    c.save()
    print(f"Invoice generated: {output_file}")

# Example usage
client = "John Doe"
items = ["Web Design", "Hosting (1 year)", "Maintenance"]
prices = [300, 100, 50]

generate_invoice(client, items, prices, "invoice_001.pdf")
