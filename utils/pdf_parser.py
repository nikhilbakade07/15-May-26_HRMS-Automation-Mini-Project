from pypdf import PdfReader

class PDFParser:
    @staticmethod
    def extract_text(pdf_path):
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    @staticmethod
    def verify_keyword_in_pdf(pdf_path, keyword):
        text = PDFParser.extract_text(pdf_path)
        return keyword in text
