from utils.gemini_client import gemini_generate
from memory.faiss_memory import FAISSMemory

class AnalystAgent:
    """Analyzes and compares extracted insights."""

    def __init__(self):
        self.memory = FAISSMemory()

    def run(self, extracted_text):
        similar_texts = self.memory.search(extracted_text, top_k=3)
        prompt = f"Compare these research excerpts:\n{similar_texts}\n\nand analyze differences/similarities."
        analysis = gemini_generate(prompt)
        return analysis
