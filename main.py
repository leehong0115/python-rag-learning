"""
Main entry point for the RAG Learning System.
Provides a CLI interface for document ingestion and querying.
"""

import os
import sys
from dotenv import load_dotenv
from src.rag_pipeline import RAGPipeline


def print_banner():
    """Print welcome banner."""
    print("\n" + "="*60)
    print("  RAG Learning System - Document Q&A")
    print("="*60)


def print_help():
    """Print available commands."""
    print("\nAvailable commands:")
    print("  ingest <file_path>  - Ingest a document (PDF, DOCX, or TXT)")
    print("  query <question>    - Ask a question about ingested documents")
    print("  clear               - Clear all ingested documents")
    print("  help                - Show this help message")
    print("  exit                - Exit the program")
    print()


def main():
    """Main function to run the RAG system."""
    # Load environment variables
    load_dotenv()

    print_banner()

    # Check for API key
    api_key = os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    if not api_key:
        print("\n⚠️  Warning: LLM_API_KEY not found in environment variables.")
        print("You can still ingest documents and retrieve context, but LLM")
        print("generation will not be available.")
        print("\nTo enable LLM features, create a .env file with:")
        print("LLM_API_KEY=your_api_key_here")
        print("LLM_BASE_URL=https://openrouter.ai/api/v1  # For OpenRouter")
        print("LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free  # Or any model\n")
    else:
        provider = "OpenRouter" if base_url and "openrouter" in base_url else "OpenAI" if not base_url else "Custom"
        print(f"\n✓ LLM configured: {provider}")
        if model:
            print(f"  Model: {model}")

    # Initialize RAG pipeline
    print("\nInitializing RAG pipeline...")
    rag = RAGPipeline()

    print_help()

    # Main loop
    while True:
        try:
            user_input = input("\n> ").strip()

            if not user_input:
                continue

            # Parse command
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()

            if command == "exit":
                print("\nGoodbye!")
                break

            elif command == "help":
                print_help()

            elif command == "ingest":
                if len(parts) < 2:
                    print("Usage: ingest <file_path>")
                    continue

                file_path = parts[1].strip()

                # Handle relative paths
                if not os.path.isabs(file_path):
                    file_path = os.path.join(os.getcwd(), file_path)

                try:
                    num_chunks = rag.ingest_document(file_path)
                except Exception as e:
                    print(f"Error ingesting document: {e}")

            elif command == "query":
                if len(parts) < 2:
                    print("Usage: query <question>")
                    continue

                question = parts[1].strip()

                try:
                    result = rag.query(question)

                    print("\n" + "="*60)
                    print("ANSWER:")
                    print("="*60)
                    print(result['answer'])

                    print("\n" + "-"*60)
                    print("RETRIEVED CONTEXT:")
                    print("-"*60)
                    for i, (doc, dist) in enumerate(zip(result['context'], result.get('distances', [])), 1):
                        print(f"\n[Chunk {i}] (Distance: {dist:.4f})")
                        print(doc[:300] + "..." if len(doc) > 300 else doc)

                except Exception as e:
                    print(f"Error processing query: {e}")

            elif command == "clear":
                confirm = input("Are you sure you want to clear all documents? (yes/no): ")
                if confirm.lower() == "yes":
                    rag.clear_documents()
                else:
                    print("Clear operation cancelled.")

            else:
                print(f"Unknown command: {command}")
                print("Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
