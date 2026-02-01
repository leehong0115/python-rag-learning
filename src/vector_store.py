"""
Vector store module for RAG system.
Handles embedding generation and vector storage using ChromaDB.
"""

from typing import List, Optional
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer


class VectorStore:
    """Manages document embeddings and retrieval."""

    def __init__(
        self,
        collection_name: str = "rag_documents",
        persist_directory: str = "./chroma_db",
        embedding_model: str = "all-MiniLM-L6-v2"
    ):
        """
        Initialize the vector store.

        Args:
            collection_name: Name of the ChromaDB collection
            persist_directory: Directory to persist the database
            embedding_model: Name of the sentence-transformers model to use
        """
        self.collection_name = collection_name
        self.persist_directory = persist_directory

        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(path=persist_directory)

        # Initialize embedding model
        print(f"Loading embedding model: {embedding_model}")
        self.embedding_model = SentenceTransformer(embedding_model)

        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks: List[str], metadata: Optional[List[dict]] = None):
        """
        Add document chunks to the vector store.

        Args:
            chunks: List of text chunks to add
            metadata: Optional list of metadata dictionaries for each chunk
        """
        if not chunks:
            return

        print(f"Generating embeddings for {len(chunks)} chunks...")
        embeddings = self.embedding_model.encode(chunks).tolist()

        # Generate IDs for the chunks
        ids = [f"doc_{i}" for i in range(len(chunks))]

        # Prepare metadata
        if metadata is None:
            metadata = [{"chunk_index": i} for i in range(len(chunks))]

        print(f"Adding {len(chunks)} chunks to vector store...")
        self.collection.add(
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadata,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 3) -> dict:
        """
        Query the vector store for relevant chunks.

        Args:
            query_text: The query text
            n_results: Number of results to return

        Returns:
            Dictionary containing results with documents, distances, and metadata
        """
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query_text]).tolist()

        # Query the collection
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )

        return results

    def clear_collection(self):
        """Clear all documents from the collection."""
        # Delete and recreate the collection
        self.client.delete_collection(name=self.collection_name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def get_collection_count(self) -> int:
        """Get the number of documents in the collection."""
        return self.collection.count()
