from pypdf import PdfReader, PdfWriter

# File name goes here
reader = PdfReader("test_five_page.pdf")

# Getting the number of pages
num_pages = reader.get_num_pages()
print(f"Total pages: ", num_pages)

# Looping through every page and splitting it
for page_num in range(num_pages):
    writer = PdfWriter()
    # Get the page number
    page = reader.pages[page_num]
    writer.add_page(page)

     # File name for this page
    output_filename = f"page_{page_num + 1}.pdf"
    print(output_filename)
    writer.write(output_filename)