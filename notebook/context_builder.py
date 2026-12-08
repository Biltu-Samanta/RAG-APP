from typing import List, Dict, Any

class ContextBuilder:
    def __init__(self, max_tokens: int = 1000):
        self.max_tokens = max_tokens

    def build_context(self, retrieved_docs: List[Dict[str, Any]]) -> str:
        context_parts = []
        current_length = 0
        for doc in retrieved_docs:
            text = doc.get("text", "")
            text_length = len(text.split())
            if current_length + text_length > self.max_tokens:
                break
            context_parts.append(text)
            current_length += text_length
        return "\n\n".join(context_parts)

    def format_prompt(self, query: str, context: str) -> str:
        return f"Question: {query}\n\nContext:\n{context}\n\nAnswer:"

def main():
    builder = ContextBuilder(max_tokens=50)
    docs = [
        {"chunk_id": 0, "text": "python is a versatile programming language."},
        {"chunk_id": 1, "text": "rag applications combine retrieval and generation."}
    ]
    context = builder.build_context(docs)
    prompt = builder.format_prompt("what is rag?", context)
    print(prompt)

if __name__ == "__main__":
    main()
