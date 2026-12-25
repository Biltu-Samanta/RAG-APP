def filter_by_length(documents, min_words):
    filtered = []
    for doc in documents:
        words = doc.split()
        if len(words) >= min_words:
            filtered.append(doc)
    return filtered


def main():
    docs = [
        "Short text.",
        "Python is a popular programming language for data science.",
        "Retrieval augmented generation combines search and language models.",
        "Tiny."
    ]
    result = filter_by_length(docs, 6)
    for r in result:
        print(f"Kept: {r}")


if __name__ == "__main__":
    main()
