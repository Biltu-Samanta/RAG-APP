def clean_text(text):
    import re
    cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned.strip().lower()


def main():
    sample = "  Retrieval-Augmented Generation (RAG) is AMAZING! \n It combines search & LLMs. "
    result = clean_text(sample)
    print(f"Cleaned text: {result}")


if __name__ == "__main__":
    main()
