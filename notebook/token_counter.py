from typing import List

class TokenCounter:
    def __init__(self, delimiter: str = " "):
        self.delimiter = delimiter

    def count(self, text: str) -> int:
        if not text:
            return 0
        return len(text.split(self.delimiter))

    def count_batch(self, texts: List[str]) -> List[int]:
        return [self.count(t) for t in texts]

def main():
    counter = TokenCounter()
    sample = "counting tokens for simple rag applications"
    total = counter.count(sample)
    print(f"Total tokens: {total}")

if __name__ == "__main__":
    main()