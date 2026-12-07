def calculate_overlap(query_tokens, doc_tokens):
    intersection = set(query_tokens).intersection(set(doc_tokens))
    return len(intersection)


def retrieve_top_document(query, documents):
    query_tokens = query.lower().split()
    best_doc = ""
    max_score = -1
    for doc in documents:
        doc_tokens = doc.lower().split()
        score = calculate_overlap(query_tokens, doc_tokens)
        if score > max_score:
            max_score = score
            best_doc = doc
    return best_doc


def main():
    docs = [
        "Python is a popular programming language for data science.",
        "Retrieval augmented generation combines search and language models.",
        "Text chunking splits large documents into smaller pieces."
    ]
    query = "search and language models"
    result = retrieve_top_document(query, docs)
    print(f"Best match: {result}")


if __name__ == "__main__":
    main()
