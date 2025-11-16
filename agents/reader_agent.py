from utils.pdf_loader import extract_text_from_pdf
from memory.faiss_memory import FAISSMemory

class ReaderAgent:
    """Extracts and stores key points from a research paper."""

    def __init__(self):
        self.memory = FAISSMemory()

    def run(self, pdf_file):
        text = extract_text_from_pdf(pdf_file)
        self.memory.add_text(text)
        self.memory.save_index()
        return text
