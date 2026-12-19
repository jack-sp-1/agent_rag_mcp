
from rag.document_loader import load_documents
from rag.text_splitter import split_text
from rag.embedding_store import generate_embeddings

documents = load_documents("knowledge_base/kafka")

all_chunks = []

for document in documents:

    chunks = split_text(
        document["content"],
        chunk_size=100,
        overlap=20
    )

    all_chunks.extend(chunks)

embeddings = generate_embeddings(all_chunks)

print("Total chunks:", len(all_chunks))
print("Embedding shape:", embeddings.shape)

print("\nFirst chunk:")
print(all_chunks[0])

print("\nFirst embedding:")
print(embeddings[0])

print("\nEmbedding dimensions:", len(embeddings[0]))
