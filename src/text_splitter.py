def chunk_text(text, chunk_size=100, overlap=20):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def main():
    sample = "This is a sample text used to demonstrate how we split long documents into smaller chunks for the retrieval augmented generation system."
    result = chunk_text(sample, 40, 10)
    for idx, chunk in enumerate(result):
        print(f"Chunk {idx}: {chunk}")

if __name__ == "__main__":
    main()
