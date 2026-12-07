def remove_stopwords(text):
    stopwords = {"is", "a", "for", "and", "the", "into", "into"}
    words = text.split()
    filtered = []
    for word in words:
        if word.lower() not in stopwords:
            filtered.append(word)
    return " ".join(filtered)


def clean_corpus(documents):
    cleaned = []
    for doc in documents:
        cleaned.append(remove_stopwords(doc))
    return cleaned


def main():
    texts = [
        "Python is a popular programming language",
        "Retrieval augmented generation combines search and the language models",
        "Text chunking splits large documents into smaller pieces"
    ]
    result = clean_corpus(texts)
    for r in result:
        print(f"Processed: {r}")


if __name__ == "__main__":
    main()
