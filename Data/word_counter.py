def count_words(text):
    words = text.split()
    return len(words)


def count_corpus_words(documents):
    counts = []
    for doc in documents:
        counts.append(count_words(doc))
    return counts


def main():
    docs = [
        "Python is a popular programming language",
        "Retrieval augmented generation combines search and language models",
        "Text chunking splits large documents into smaller pieces"
    ]
    result = count_corpus_words(docs)
    for d, c in zip(docs, result):
        print(f"Document: {d} | Word Count: {c}")


if __name__ == "__main__":
    main()
