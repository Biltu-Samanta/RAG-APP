def split_into_sentences(text):
    raw_sentences = text.replace("!", ".").replace("?", ".").split(".")
    sentences = []
    for sentence in raw_sentences:
        stripped = sentence.strip()
        if stripped:
            sentences.append(stripped)
    return sentences


def split_corpus(documents):
    corpus_sentences = []
    for doc in documents:
        corpus_sentences.append(split_into_sentences(doc))
    return corpus_sentences


def main():
    docs = [
        "Python is great. Data science is fun! Do you agree?",
        "Retrieval augmented generation works well. It combines search."
    ]
    result = split_corpus(docs)
    for r in result:
        print(f"Split: {r}")


if __name__ == "__main__":
    main()
