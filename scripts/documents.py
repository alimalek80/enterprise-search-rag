from pathlib import Path

data_folder = Path("data/confluence")

def load_documents():
    documents = []
    for file in data_folder.glob("*.txt"):
        text = file.read_text(encoding="utf-8")
        documents.append({"name": file.name, "text": text})
    return documents

if __name__ == "__main__":
    documents = load_documents()
    print("Number of documents:", len(documents))
    print("Example:", documents[0]["name"])