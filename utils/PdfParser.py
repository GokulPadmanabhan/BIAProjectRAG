import fitz  # PyMuPDF

class PdfParser:
    @staticmethod
    def ExtractChunks(PdfPath):
        """
        Extracts text chunks from a PDF file.
        Each chunk is a paragraph with its page number.
        """
        Document = fitz.open(PdfPath)
        Chunks = []

        for PageNumber in range(len(Document)):
            Page = Document.load_page(PageNumber)
            Text = Page.get_text()

            for Paragraph in Text.split('\n\n'):
                Paragraph = Paragraph.strip()
                if Paragraph:
                    Chunks.append({
                        "Content": Paragraph,
                        "Source": f"Page {PageNumber + 1}"
                    })

        return Chunks