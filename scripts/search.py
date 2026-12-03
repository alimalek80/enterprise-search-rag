from documents import load_documents

print("Loading documents...")
documents = load_documents()
print("Loaded", len(documents), "documents")

while True:
    query = input("\nSearch (press Enter to quit): ").lower()
    if not query:
        break

    words = query.split()
    results = []

    for document in documents:
        text = document["text"].lower()
        score = 0
        for word in words:
            score += text.count(word)

        if score > 0:
            results.append((score, document["name"]))

    results.sort(reverse=True)
    for score, name in results[:5]:
        print(score, name.split("__")[1])

    if not results:
        print("No document found.")