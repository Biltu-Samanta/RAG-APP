def clean_text(text):
    lowered = text.lower()
    stripped = lowered.strip()
    return " ".join(stripped.split())


def clean_documents(documents):
    cleaned_docs = []
    for doc in documents:
        cleaned_docs.append(clean_text(doc))
    return cleaned_docs


def main():
    docs = [
        "  Python is a popular programming language for data science.  ",
        "Retrieval augmented generation combines search and language models.",
        "  Text chunking splits large documents into smaller pieces.   "
    ]
    result = clean_documents(docs)
    for d in result:
        print(f"Cleaned: {d}")


if __name__ == "__main__":
    main()
