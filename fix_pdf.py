from pypdf import PdfReader, PdfWriter

# Original PDF
input_pdf = "data/sample_faq.pdf"

# Fixed PDF
output_pdf = "data/sample_faq_fixed.pdf"

try:
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)

    print(f"✅ Fixed PDF saved as {output_pdf}")
except Exception as e:
    print(f"❌ Cannot fix PDF: {e}")
