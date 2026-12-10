def build_context(documents, max_length=500):
    context = ""
    for doc in documents:
        if len(context) + len(doc) + 1 <= max_length:
            if context:
                context += "\n" + doc
            else:
                context = doc
        else:
            break
    return context


def main():
    docs = [
        "Python is a popular programming language for data science.",
        "Retrieval augmented generation combines search and language models.",
        "Text chunking splits large documents into smaller pieces."
    ]
    result = build_context(docs, max_length=120)
    print(f"Built context:\n{result}")


if __name__ == "__main__":
    main()
