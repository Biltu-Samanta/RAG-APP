def load_document(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""

def main():
    path = "sample.txt"
    content = load_document(path)
    if content:
        print(f"Loaded {len(content)} characters")
    else:
        print("File not found")

if __name__ == "__main__":
    main()