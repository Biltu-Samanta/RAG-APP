import json
import os
from typing import List, Dict, Any

class EmbeddingPipeline:
    def __init__(self, batch_size: int = 32):
        self.batch_size = batch_size
        self.cache: Dict[str, List[float]] = {}

    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        if not text:
            return []
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        embeddings = []
        for text in texts:
            if text in self.cache:
                embeddings.append(self.cache[text])
                continue
            simulated_vector = [float(ord(c)) / 255.0 for c in text[:16]]
            while len(simulated_vector) < 16:
                simulated_vector.append(0.0)
            self.cache[text] = simulated_vector
            embeddings.append(simulated_vector)
        return embeddings

    def process_document(self, filepath: str) -> List[Dict[str, Any]]:
        if not os.path.exists(filepath):
            raise FileNotFoundError(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        chunks = self.chunk_text(content)
        vectors = self.generate_embeddings(chunks)
        result = []
        for idx, (chunk, vector) in enumerate(zip(chunks, vectors)):
            result.append({
                "chunk_id": idx,
                "text": chunk,
                "embedding": vector
            })
        return result

def main():
    pipeline = EmbeddingPipeline()
    sample_path = "sample_doc.txt"
    try:
        with open(sample_path, "w", encoding="utf-8") as f:
            f.write("This is a test document used for testing the embedding pipeline functionality.")
        data = pipeline.process_document(sample_path)
        print(json.dumps(data, indent=2))
    finally:
        if os.path.exists(sample_path):
            os.remove(sample_path)

if __name__ == "__main__":
    main()