def normalize_text(text):
    cleaned = text.strip()
    while "  " in cleaned:
        cleaned = cleaned.replace("  ", " ")
    return cleaned


def main():
    raw_text = "   Retrieval    augmented   generation   is   cool.   "
    result = normalize_text(raw_text)
    print(f"Normalized text:\n{result}")


if __name__ == "__main__":
    main()
