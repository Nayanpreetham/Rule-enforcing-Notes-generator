from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os
import json
from config.settings import settings

class RetrievalAgent:
    def __init__(self):
        self.text_chunks = []
        self.vectorizer = TfidfVectorizer()
        self.embeddings = None
        self.storage_path = "data/vectorstore"
        self.load_index()

    def _split_text(self, text):
        # simple chunking by sentences, fallback for small docs
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        chunks = []
        for line in lines:
            if len(line) <= settings.chunk_size:
                chunks.append(line)
            else:
                for i in range(0, len(line), settings.chunk_size - settings.chunk_overlap):
                    chunks.append(line[i : i + settings.chunk_size])
        return chunks

    def _embed_texts(self):
        if not self.text_chunks:
            self.embeddings = None
            return
        self.embeddings = self.vectorizer.fit_transform(self.text_chunks)

    def add_documents(self, documents):
        for doc in documents:
            chunks = self._split_text(doc)
            self.text_chunks.extend(chunks)
        self._embed_texts()
        self.save_index()

    def retrieve(self, query, k=settings.top_k):
        if not self.text_chunks or self.embeddings is None:
            return []
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.embeddings).flatten()
        best_idx = similarities.argsort()[::-1][:k]
        return [self.text_chunks[i] for i in best_idx if i < len(self.text_chunks)]

    def save_index(self):
        os.makedirs(self.storage_path, exist_ok=True)
        with open(os.path.join(self.storage_path, "chunks.json"), "w", encoding="utf-8") as f:
            json.dump(self.text_chunks, f, ensure_ascii=False, indent=2)

    def load_index(self):
        chunks_file = os.path.join(self.storage_path, "chunks.json")
        if os.path.exists(chunks_file):
            try:
                with open(chunks_file, "r", encoding="utf-8") as f:
                    self.text_chunks = json.load(f)
                self._embed_texts()
            except Exception:
                self.text_chunks = []
                self.embeddings = None