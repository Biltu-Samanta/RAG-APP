def convert_to_uppercase(text):
    return text.upper()


def convert_corpus(documents):
    converted_docs = []
    for doc in documents:
        converted_docs.append(convert_to_uppercase(doc))
    return converted_docs


def main():
    docs = [
        "python is great for data science",
        "retrieval augmented generation is powerful",
        "text processing is essential"
    ]
    result = convert_corpus(docs)
    for r in result:
        print(f"Converted: {r}")


if __name__ == "__main__":
    main()
