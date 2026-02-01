# RAG Learning System

A simple and educational implementation of Retrieval-Augmented Generation (RAG) in Python. This project helps you understand how RAG systems work by allowing you to ingest documents and ask questions about them.

## What is RAG?

RAG (Retrieval-Augmented Generation) is a technique that combines:
1. **Retrieval**: Finding relevant information from a document database
2. **Generation**: Using an LLM to generate answers based on retrieved context

This approach allows AI systems to answer questions based on your specific documents rather than just their pre-trained knowledge.

## Features

- Document ingestion (PDF, DOCX, TXT)
- Text chunking with overlap for better context
- Vector embeddings using sentence-transformers (local, no API needed)
- Vector storage with ChromaDB
- Semantic search and retrieval
- Question answering with OpenAI GPT (optional)
- Simple CLI interface

## Project Structure

```
rag/
├── src/
│   ├── __init__.py
│   ├── document_loader.py    # Load documents from various formats
│   ├── chunker.py             # Split documents into chunks
│   ├── vector_store.py        # Handle embeddings and vector storage
│   └── rag_pipeline.py        # Main RAG orchestration
├── main.py                    # CLI interface
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Setup Instructions

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

### 2. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. (Optional) Configure LLM API

If you want to use an LLM for answer generation, create a `.env` file in the project root.

**Option A: OpenRouter (Recommended - Access to many models)**

Get a free API key from [openrouter.ai](https://openrouter.ai/)

```env
LLM_API_KEY=your_openrouter_api_key_here
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

Popular OpenRouter models:
- `meta-llama/llama-3.1-8b-instruct:free` (Free)
- `google/gemini-2.0-flash-exp:free` (Free)
- `anthropic/claude-3.5-sonnet` (Paid)
- `openai/gpt-4-turbo` (Paid)

**Option B: OpenAI (Direct)**

```env
LLM_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-3.5-turbo
```

**Note:** The system works without any LLM! It will still retrieve relevant chunks from your documents even without an API key.

## Usage

### Start the System

```bash
python main.py
```

### Available Commands

1. **Ingest a document:**
   ```
   > ingest path/to/your/offer_letter.pdf
   ```

2. **Ask a question:**
   ```
   > query What is the salary mentioned in the offer letter?
   ```

3. **Clear all documents:**
   ```
   > clear
   ```

4. **Get help:**
   ```
   > help
   ```

5. **Exit:**
   ```
   > exit
   ```

## How It Works

### 1. Document Ingestion
- Load document from file (PDF, DOCX, or TXT)
- Extract text content
- Split into overlapping chunks (~500 characters each)
- Generate embeddings for each chunk using sentence-transformers
- Store in ChromaDB vector database

### 2. Query Processing
- Convert user question into an embedding
- Find most similar chunks using cosine similarity
- (Optional) Send chunks + question to GPT for answer generation
- Return answer and source context

## Example Workflow

```bash
> ingest my_offer_letter.pdf

=== Ingesting document: my_offer_letter.pdf ===
Loading document...
Loaded 5234 characters
Chunking document...
Created 12 chunks
Loading embedding model: all-MiniLM-L6-v2
Generating embeddings for 12 chunks...
Adding 12 chunks to vector store...
✓ Successfully ingested document with 12 chunks

> query What is the starting date?

=== Processing question ===
Question: What is the starting date?
Retrieving top 3 relevant chunks...
Retrieved 3 chunks
Generating answer...

============================================================
ANSWER:
============================================================
According to the offer letter, your starting date is January 15, 2024.

------------------------------------------------------------
RETRIEVED CONTEXT:
------------------------------------------------------------

[Chunk 1] (Distance: 0.3421)
Your employment will begin on January 15, 2024. Please report
to the HR department at 9:00 AM on your first day...

[Chunk 2] (Distance: 0.4532)
This offer is contingent upon successful completion of a
background check before your start date of January 15, 2024...
```

## Learning Points

### Key RAG Concepts Demonstrated:

1. **Chunking Strategy**: Breaking documents into smaller pieces for better retrieval
2. **Embeddings**: Converting text into numerical vectors that capture meaning
3. **Vector Similarity**: Finding relevant content using cosine similarity
4. **Context Window**: Sending only relevant chunks to the LLM
5. **Prompt Engineering**: Structuring prompts to include retrieved context

## Customization

### Adjust Chunk Size

Edit the values in [main.py](main.py):
```python
rag = RAGPipeline(
    chunk_size=500,      # Increase for longer chunks
    chunk_overlap=50     # Increase for more overlap
)
```

### Change Embedding Model

Edit [src/vector_store.py](src/vector_store.py):
```python
# Other options: 'all-mpnet-base-v2', 'multi-qa-MiniLM-L6-cos-v1'
embedding_model="all-MiniLM-L6-v2"
```

### Use a Different LLM

Edit [src/rag_pipeline.py](src/rag_pipeline.py) to use different models:
```python
self.llm = ChatOpenAI(
    model="gpt-4",  # or "gpt-3.5-turbo", "gpt-4-turbo", etc.
    temperature=0.7
)
```

## Troubleshooting

### "ModuleNotFoundError"
Make sure your virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### "File not found" errors
Use absolute paths or paths relative to the project root:
```
> ingest ./documents/offer_letter.pdf
```

### Out of memory
Reduce chunk size or use a smaller embedding model.

## Next Steps for Learning

1. Try different types of documents
2. Experiment with different chunk sizes and overlap
3. Compare different embedding models
4. Add metadata filtering (e.g., filter by document type)
5. Implement conversation history for multi-turn Q&A
6. Add support for web scraping and URLs
7. Try local LLMs (Ollama, llama.cpp) instead of OpenAI

## Resources

- [LangChain Documentation](https://python.langchain.com/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

## License

This is an educational project. Feel free to modify and use for learning purposes.
