from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def python_to_pdf(script_path, pdf_path):
    # Read script content
    with open(script_path, "r") as f:
        script_content = f.readlines()

    # Setup PDF
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter
    c.setFont("Courier", 9)

    line_height = 11
    x_margin = 40
    y_position = height - 40

    # Write each line of code to the PDF
    for line in script_content:
        if y_position < 40:  # start new page if out of space
            c.showPage()
            c.setFont("Courier", 9)
            y_position = height - 40
        c.drawString(x_margin, y_position, line.rstrip("\n"))
        y_position -= line_height

    c.save()
    print(f"✅ PDF created: {pdf_path}")

if __name__ == "__main__":
    # Change these file names if needed
    python_file = "etl_load_shipments.py"          # Your Python script
    output_pdf = "etl_load_shipments_exact.pdf"    # Desired output
    python_to_pdf(python_file, output_pdf)
