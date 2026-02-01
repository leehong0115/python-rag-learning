"""
RAG Pipeline module.
Orchestrates the full RAG workflow: ingestion, retrieval, and generation.
"""

import os
from typing import List, Optional
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

from src.document_loader import DocumentLoader
from src.chunker import TextChunker
from src.vector_store import VectorStore


class RAGPipeline:
    """Main RAG pipeline for document ingestion and question answering."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        base_url: Optional[str] = None,
        chunk_size: int = 500,
        chunk_overlap: int = 50,
        collection_name: str = "rag_documents"
    ):
        """
        Initialize the RAG pipeline.

        Args:
            api_key: API key (if None, will try to get from env)
            model: Model name (if None, will try to get from env or use default)
            base_url: API base URL (if None, will try to get from env or use OpenAI)
            chunk_size: Size of text chunks
            chunk_overlap: Overlap between chunks
            collection_name: Name for the vector store collection
        """
        # Initialize components
        self.document_loader = DocumentLoader()
        self.chunker = TextChunker(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        self.vector_store = VectorStore(collection_name=collection_name)

        # Get configuration from environment or parameters
        api_key = api_key or os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
        model = model or os.getenv("LLM_MODEL") or "gpt-3.5-turbo"
        base_url = base_url or os.getenv("LLM_BASE_URL")

        # Initialize LLM
        if api_key:
            llm_kwargs = {
                "api_key": api_key,
                "model": model,
                "temperature": 0.7
            }

            # Add base_url if using OpenRouter or other provider
            if base_url:
                llm_kwargs["base_url"] = base_url
                print(f"Using custom LLM endpoint: {base_url}")
                print(f"Model: {model}")

            self.llm = ChatOpenAI(**llm_kwargs)
        else:
            self.llm = None
            print("Warning: No API key provided. LLM functionality disabled.")
            print("Set LLM_API_KEY in .env file to enable answer generation.")

        # Define the RAG prompt template
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful assistant that answers questions based on the provided context.
Use the context below to answer the user's question. If the answer cannot be found in the context, say so.

Context:
{context}
"""),
            ("user", "{question}")
        ])

    def ingest_document(self, file_path: str) -> int:
        """
        Ingest a document into the RAG system.

        Args:
            file_path: Path to the document file

        Returns:
            Number of chunks created
        """
        print(f"\n=== Ingesting document: {file_path} ===")

        # Load the document
        print("Loading document...")
        text = self.document_loader.load_document(file_path)
        print(f"Loaded {len(text)} characters")

        # Chunk the text
        print("Chunking document...")
        chunks = self.chunker.chunk_text(text)
        print(f"Created {len(chunks)} chunks")

        # Add to vector store
        metadata = [{"source": file_path, "chunk_index": i} for i in range(len(chunks))]
        self.vector_store.add_documents(chunks, metadata)

        print(f"✓ Successfully ingested document with {len(chunks)} chunks")
        return len(chunks)

    def query(self, question: str, n_results: int = 3) -> dict:
        """
        Query the RAG system.

        Args:
            question: The question to ask
            n_results: Number of relevant chunks to retrieve

        Returns:
            Dictionary containing the answer and retrieved context
        """
        print(f"\n=== Processing question ===")
        print(f"Question: {question}")

        # Check if collection has documents
        if self.vector_store.get_collection_count() == 0:
            return {
                "answer": "No documents have been ingested yet. Please ingest a document first.",
                "context": [],
                "error": "No documents in collection"
            }

        # Retrieve relevant chunks
        print(f"Retrieving top {n_results} relevant chunks...")
        results = self.vector_store.query(question, n_results=n_results)

        # Extract documents and metadata
        retrieved_docs = results.get('documents', [[]])[0]
        distances = results.get('distances', [[]])[0]

        print(f"Retrieved {len(retrieved_docs)} chunks")

        # If no LLM is available, just return the retrieved context
        if self.llm is None:
            return {
                "answer": "LLM not configured. Here are the relevant chunks from the document.",
                "context": retrieved_docs,
                "distances": distances
            }

        # Generate answer using LLM
        print("Generating answer...")
        context = "\n\n".join(retrieved_docs)
        messages = self.prompt_template.format_messages(
            context=context,
            question=question
        )

        response = self.llm.invoke(messages)
        answer = response.content

        return {
            "answer": answer,
            "context": retrieved_docs,
            "distances": distances
        }

    def clear_documents(self):
        """Clear all documents from the vector store."""
        self.vector_store.clear_collection()
        print("✓ All documents cleared from the system")
