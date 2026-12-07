def extract_keywords(text):
    words = text.lower().split()
    stopwords = {"is", "a", "the", "and", "to", "of", "in", "for", "on", "with"}
    filtered = [w for w in words if w not in stopwords and len(w) > 2]
    freq = {}
    for word in filtered:
        freq[word] = freq.get(word, 0) + 1
    sorted_keywords = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [k[0] for k in sorted_keywords]


def main():
    sample = "Retrieval augmented generation combines search and language models to improve accuracy."
    keywords = extract_keywords(sample)
    print(f"Extracted keywords: {keywords}")


if __name__ == "__main__":
    main()
