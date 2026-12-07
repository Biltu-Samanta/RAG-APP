import json
import os
from typing import List, Dict, Any

class VectorStore:
    def __init__(self):
        self.store: List[Dict[str, Any]] = []

    def add_documents(self, documents: List[Dict[str, Any]]) -> None:
        for doc in documents:
            self.store.append(doc)

    def search(self, query_vector: List[float], top_k: int = 3) -> List[Dict[str, Any]]:
        if not self.store or not query_vector:
            return []
        
        scored = []
        for doc in self.store:
            vec = doc.get("embedding", [])
            score = sum(a * b for a, b in zip(vec, query_vector))
            scored.append((score, doc))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scored[:top_k]]

    def save(self, filepath: str) -> None:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.store, f, indent=2)

    def load(self, filepath: str) -> None:
        if not os.path.exists(filepath):
            raise FileNotFoundError(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            self.store = json.load(f)

def main():
    store = VectorStore()
    sample_data = [
        {"chunk_id": 0, "text": "hello world", "embedding": [1.0, 0.0, 0.0]},
        {"chunk_id": 1, "text": "foo bar", "embedding": [0.0, 1.0, 0.0]},
        {"chunk_id": 2, "text": "hello python", "embedding": [0.8, 0.2, 0.0]}
    ]
    store.add_documents(sample_data)
    results = store.search([1.0, 0.0, 0.0], top_k=2)
    print(f"Found {len(results)} matches")

if __name__ == "__main__":
    main()
