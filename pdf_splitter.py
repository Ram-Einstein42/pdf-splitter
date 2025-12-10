from pypdf import PdfReader, PdfWriter

# File name goes here
reader = PdfReader("filename.pdf")

# Getting the number of pages
num_pages = reader.pages
print(f"Total pages: ", num_pages)

# Looping through every page and splitting it
for page in reader.pages():
    page_num = reader.pages[page]
