def count_tokens(text):
    tokens = text.split()
    return len(tokens)


def analyze_tokens(documents):
    totals = []
    for doc in documents:
        count = count_tokens(doc)
        totals.append((doc, count))
    return totals


def main():
    docs = [
        "Python is a popular programming language.",
        "Retrieval augmented generation combines search and language models."
    ]
    results = analyze_tokens(docs)
    for doc, count in results:
        print(f"Tokens: {count} - {doc}")


if __name__ == "__main__":
    main()
