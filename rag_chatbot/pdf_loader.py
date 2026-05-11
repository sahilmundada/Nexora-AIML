import fitz  # PyMuPDF
import os

def load_pdf(file_path):
    """
    Loads a PDF file and extracts its text.
    """
    # Check if the file exists, raise FileNotFoundError if not
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    # Open the PDF using PyMuPDF
    doc = fitz.open(file_path)
    
    extracted_text = []
    
    # Loop through each page and extract text
    for page in doc:
        text = page.get_text("text")
        if text:
            extracted_text.append(text)
            
    # Concatenate all page text with a newline separator
    full_text = "\n".join(extracted_text)
    
    # Raise ValueError if no text is extracted
    if not full_text.strip():
        raise ValueError("No text could be extracted from the PDF.")
        
    # Return the full extracted text as a string
    return full_text
