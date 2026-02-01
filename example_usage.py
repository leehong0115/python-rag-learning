"""
Example usage of the RAG system as a Python library.
This shows how to use the RAG components programmatically instead of via CLI.
"""

from dotenv import load_dotenv
from src.rag_pipeline import RAGPipeline


def main():
    # Load environment variables
    load_dotenv()

    # Initialize the RAG pipeline
    print("Initializing RAG pipeline...")
    rag = RAGPipeline(
        chunk_size=500,
        chunk_overlap=50,
        collection_name="my_documents"
    )

    # Example 1: Ingest a document
    print("\n" + "="*60)
    print("Example 1: Ingesting a document")
    print("="*60)

    # Replace with your actual document path
    document_path = "path/to/your/offer_letter.pdf"

    try:
        num_chunks = rag.ingest_document(document_path)
        print(f"\nSuccessfully ingested {num_chunks} chunks")
    except FileNotFoundError:
        print(f"\nDocument not found: {document_path}")
        print("Please update the document_path variable with your actual file path")
        print("\nFor now, let's skip to showing how queries work...")

    # Example 2: Query the system
    print("\n" + "="*60)
    print("Example 2: Querying the system")
    print("="*60)

    questions = [
        "What is the salary mentioned?",
        "When is the start date?",
        "What are the benefits?",
    ]

    for question in questions:
        print(f"\nQuestion: {question}")
        print("-" * 60)

        try:
            result = rag.query(question, n_results=3)

            print(f"\nAnswer: {result['answer']}")
            print(f"\nRetrieved {len(result['context'])} relevant chunks")

            # Optionally print the retrieved context
            # for i, chunk in enumerate(result['context'], 1):
            #     print(f"\nChunk {i}:")
            #     print(chunk[:200] + "..." if len(chunk) > 200 else chunk)

        except Exception as e:
            print(f"Error: {e}")

    # Example 3: Clear the collection (optional)
    print("\n" + "="*60)
    print("Example 3: Managing the vector store")
    print("="*60)

    count = rag.vector_store.get_collection_count()
    print(f"\nCurrent number of chunks in store: {count}")

    # Uncomment to clear:
    # rag.clear_documents()
    # print("All documents cleared")


if __name__ == "__main__":
    main()
