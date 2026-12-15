def format_prompt(query, context):
    template = "Context:\n{context}\n\nQuestion:\n{query}\n\nAnswer:"
    return template.format(context=context, query=query)


def main():
    query = "What is RAG?"
    context = "Retrieval augmented generation combines search and language models."
    result = format_prompt(query, context)
    print(f"Formatted prompt:\n{result}")


if __name__ == "__main__":
    main()
