from docx2pdf import convert
import os

# Path to your Word file
word_file = r"C:\Users\suprita jogin\support-agent\data\sample_faq.docx"

# Output folder (data folder)
output_folder = r"C:\Users\suprita jogin\support-agent\data"

# Check if Word file exists
if not os.path.isfile(word_file):
    print("❌ Word file not found!")
else:
    try:
        # Convert Word to PDF
        convert(word_file, output_folder)
        print(f"✅ PDF created successfully in {output_folder}")
    except Exception as e:
        print("❌ Error creating PDF:", e)
