from typing import List, Dict, Any

class SimpleRetriever:
    def __init__(self, documents: List[Dict[str, Any]]):
        self.documents = documents

    def retrieve(self, query: str, top_k: int = 2) -> List[Dict[str, Any]]:
        query_terms = set(query.lower().split())
        scored = []
        for doc in self.documents:
            text = doc.get("text", "").lower()
            doc_terms = set(text.split())
            overlap = len(query_terms.intersection(doc_terms))
            scored.append((overlap, doc))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scored[:top_k]]

def main():
    docs = [
        {"id": 1, "text": "python programming for beginners"},
        {"id": 2, "text": "advanced machine learning concepts"},
        {"id": 3, "text": "python fundamentals and syntax"}
    ]
    retriever = SimpleRetriever(docs)
    results = retriever.retrieve("python programming", top_k=2)
    print(f"Retrieved {len(results)} documents")

if __name__ == "__main__":
    main()