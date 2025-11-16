import faiss
import numpy as np
import os
import json
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

class FAISSMemory:
    def __init__(self, index_path=None):
        self.index_path = index_path or os.getenv("FAISS_INDEX_PATH", "./memory/faiss_index")
        self.texts_path = self.index_path + "_texts.json"
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.texts = []
        self._load_index()

    def _load_index(self):
        """Load FAISS index and text metadata."""
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)
        else:
            self.index = faiss.IndexFlatL2(384)

        # Load text metadata if available
        if os.path.exists(self.texts_path):
            with open(self.texts_path, "r", encoding="utf-8") as f:
                self.texts = json.load(f)

    def add_text(self, text):
        """Add text and its embedding to FAISS index."""
        embedding = self.model.encode([text])
        self.index.add(np.array(embedding, dtype="float32"))
        self.texts.append(text)
        self.save_index()

    def search(self, query, top_k=3):
        """Search similar texts from memory."""
        if len(self.texts) == 0:
            return ["No previous texts found in memory."]
        
        q_vec = self.model.encode([query])
        D, I = self.index.search(np.array(q_vec, dtype="float32"), top_k)

        # Ensure indices are valid
        valid_indices = [i for i in I[0] if 0 <= i < len(self.texts)]
        if not valid_indices:
            return ["No valid matches found in FAISS index."]
        
        results = [self.texts[i] for i in valid_indices]
        return results

    def save_index(self):
        """Save FAISS index and texts."""
        faiss.write_index(self.index, self.index_path)
        with open(self.texts_path, "w", encoding="utf-8") as f:
            json.dump(self.texts, f, ensure_ascii=False, indent=2)
