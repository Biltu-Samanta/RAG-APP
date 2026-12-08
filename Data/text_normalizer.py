def normalize_punctuation(text):
    normalized = text.replace(",", " ").replace(".", " ").replace("!", " ")
    return " ".join(normalized.split())


def normalize_corpus(documents):
    normalized_docs = []
    for doc in documents:
        normalized_docs.append(normalize_punctuation(doc))
    return normalized_docs


def main():
    docs = [
        "Hello, world! Python is great.",
        "Retrieval-augmented generation works well, doesn't it?",
        "Data science, machine learning, and AI."
    ]
    result = normalize_corpus(docs)
    for r in result:
        print(f"Normalized: {r}")


if __name__ == "__main__":
    main()
