import re
from typing import List

class TextNormalizer:
    def __init__(self, lowercase: bool = True, remove_punctuation: bool = True):
        self.lowercase = lowercase
        self.remove_punctuation = remove_punctuation

    def normalize(self, text: str) -> str:
        if not text:
            return ""
        if self.lowercase:
            text = text.lower()
        if self.remove_punctuation:
            text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def normalize_batch(self, texts: List[str]) -> List[str]:
        return [self.normalize(t) for t in texts]

def main():
    normalizer = TextNormalizer()
    sample = "  Hello, RAG World! This is a test...   "
    cleaned = normalizer.normalize(sample)
    print(f"Original: '{sample}'")
    print(f"Cleaned: '{cleaned}'")

if __name__ == "__main__":
    main()
