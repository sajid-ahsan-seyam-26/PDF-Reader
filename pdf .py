import PyPDF2

# Function to read PDF from file
def read_pdf_from_file(file_path):
    try:
        
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            print(f"Total pages: {total_pages}")
            
           
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                print(f"Page {page_num + 1}:")
                print(text)
                print("\n" + "-" * 50 + "\n")
    except Exception as e:
        print(f"An error occurred: {e}")

uploaded_file_path = "path_to_your_uploaded_file.pdf"  
read_pdf_from_file(uploaded_file_path)