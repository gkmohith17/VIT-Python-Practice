import PyPDF2
import docx
import os
import logging
from striprtf.striprtf import rtf_to_text

def _extract_text_from_pdf(self, file_path: str) -> bool:
        """Extracts text content from the PDF file."""
        # ** Fixed hardcoded path **
        if not file_path or not isinstance(file_path, str):
             logging.error("Invalid pdf_path provided for text extraction.")
             return False
        file_extension = os.path.splitext(file_path)[1].lower()

        try:
            text = ""
            if file_extension == '.pdf':
                # pdf_path = r'D:\anomaly_game\anomaly_b_branch\Anomaly_B\src\anomaly_pdf.pdf' # Removed hardcoded path
                with open(file_path, 'rb') as file:
                    reader = PyPDF2.PdfReader(file)
                    num_pages = len(reader.pages)
                    logging.info(f"Reading {num_pages} pages from {file_path}")
                    for i, page in enumerate(reader.pages):
                        # print(i) # Original debug print
                        try:
                            page_text = page.extract_text()
                            # print(page_text) # Original debug print
                            if page_text:
                                text += page_text + "\n"
                            # else: # Reduce noise, only log errors
                            #     logging.warning(f"No text extracted from page {i+1} of {pdf_path}")
                        except Exception as page_e:
                            logging.error(f"Error extracting text from page {i+1} of {file_path}: {page_e}")
            
            elif file_extension == '.txt':
                # Text file extraction
                logging.info(f"Reading text file: {file_path}")
                with open(file_path, 'r', encoding='utf-8') as file:
                    text = file.read()
                    
            elif file_extension == '.docx':
                # Word document extraction
                try:
                    import docx
                    logging.info(f"Reading Word document: {file_path}")
                    doc = docx.Document(file_path)
                    text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
                except ImportError:
                    logging.error("python-docx package not installed. Unable to process DOCX file.")
                    return False
                    
            elif file_extension == '.rtf':
                # RTF file extraction
                try:
                    from striprtf.striprtf import rtf_to_text
                    logging.info(f"Reading RTF file: {file_path}")
                    with open(file_path, 'r', encoding='utf-8') as file:
                        rtf_content = file.read()
                        text = rtf_to_text(rtf_content)
                except ImportError:
                    logging.error("striprtf package not installed. Unable to process RTF file.")
                    return False
                    
            else:
                logging.error(f"Unsupported file format: {file_extension}")
                return False

            self.raw_text = text
            logging.info(f"Extracted {len(self.raw_text)} characters from PDF: {file_path}")
            return bool(self.raw_text) # Return True if text was extracted
        except FileNotFoundError:
            logging.error(f"PDF file not found at {file_path}")
            return False
        except Exception as e:
            logging.error(f"Failed to open or read PDF {file_path}: {e}", exc_info=True)
            return False
        
file_path = "D:\VIT 2022-26\Coding\Python\prompt.txt"
reader = FileReader()
reader._extract_text_from_pdf(file_path)