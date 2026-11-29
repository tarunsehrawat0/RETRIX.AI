
from pathlib import Path

from backend.document_loader import load_document
from backend.text_cleaner import clean_documents
from backend.chunking import simple_chunking
from backend.embeddings import EmbeddingModel
from backend.vector_store import FAISSVectorStore
from backend.bm25_search import BM25Retriever
from backend.hybrid_search import HybridRetriever
from backend.reranker import DocumentReranker


def main():

    print("\n" + "=" * 60)
    print("             RETRIX AI - BACKEND TEST")
    print("=" * 60)

    # 1. Check PDF file
    file_path = Path("data/uploads/sample.pdf")

    if not file_path.exists():
        print("\nERROR: PDF file not found!")
        print("Please add sample.pdf inside data/uploads/")
        return

    # 2. Load document
    print("\n[1] Loading document...")

    documents = load_document(str(file_path))

    if not documents:
        print("No text found in the document.")
        return

    print("Documents loaded:", len(documents))

    # 3. Clean document
    print("\n[2] Cleaning extracted text...")

    documents = clean_documents(documents)

    print("Cleaning completed!")

    # 4. Create chunks
    print("\n[3] Creating text chunks...")

    chunks = simple_chunking(
        documents,
        chunk_size=300,
        overlap=50
    )

    if not chunks:
        print("No chunks created.")
        return

    print("Total chunks:", len(chunks))

    # 5. Generate embeddings
    print("\n[4] Loading embedding model...")

    embedding_model = EmbeddingModel()

    print("Generating embeddings...")

    vectors = embedding_model.embed_documents(chunks)

    print("Embedding shape:", vectors.shape)

    # 6. Create FAISS vector store
    print("\n[5] Creating FAISS vector store...")

    vector_store = FAISSVectorStore(
        dimension=vectors.shape[1]
    )

    vector_store.add_documents(
        chunks,
        vectors
    )

    print("FAISS index created successfully!")

    # 7. Create BM25 retriever
    print("\n[6] Initializing BM25 search...")

    bm25 = BM25Retriever(chunks)

    print("BM25 initialized successfully!")

    # 8. Create hybrid search
    print("\n[7] Initializing hybrid search...")

    hybrid = HybridRetriever(
        vector_store,
        bm25
    )

    print("Hybrid search initialized!")

    # 9. Ask a question
    question = input(
        "\nEnter your question about the PDF: "
    ).strip()

    if not question:
        print("Please enter a question.")
        return

    print("\nQuestion:", question)

    # 10. Generate query embedding
    print("\n[8] Searching relevant documents...")

    query_vector = embedding_model.embed_query(
        question
    )

    # 11. Hybrid retrieval
    results = hybrid.search(
        question,
        query_vector,
        top_k=5,
        candidate_k=20
    )

    if not results:
        print("No relevant results found.")
        return

    print("Retrieved chunks:", len(results))

    # 12. Reranking
    print("\n[9] Reranking search results...")

    reranker = DocumentReranker()

    final_results = reranker.rerank(
        question,
        results,
        top_k=3
    )

    # 13. Display final results
    print("\n" + "=" * 60)
    print("              FINAL SEARCH RESULTS")
    print("=" * 60)

    for index, result in enumerate(
        final_results,
        start=1
    ):

        print(f"\nRESULT {index}")
        print("-" * 50)

        print("Source:", result.get("source"))
        print("Page:", result.get("page"))
        print("Chunk ID:", result.get("chunk_id"))

        print(
            "Rerank Score:",
            result.get("rerank_score")
        )

        print("\nRetrieved Text:")
        print(result["text"])

    print("\n" + "=" * 60)
    print("        RETRIX AI BACKEND TEST COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()