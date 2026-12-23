def rank_documents(query, documents):
    query_terms = set(query.lower().split())
    scored = []
    for doc in documents:
        doc_terms = set(doc.lower().split())
        score = len(query_terms.intersection(doc_terms))
        scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [doc for score, doc in scored]


def main():
    query = "search and language models"
    docs = [
        "Python is a popular programming language for data science.",
        "Retrieval augmented generation combines search and language models.",
        "Text chunking splits large documents into smaller pieces."
    ]
    result = rank_documents(query, docs)
    print(f"Ranked documents:\n{result}")


if __name__ == "__main__":
    main()
