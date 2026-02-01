"""
Document loader module for RAG system.
Supports loading text files, PDFs, and DOCX files.
"""

import os
from typing import List
from pypdf import PdfReader
from docx import Document


class DocumentLoader:
    """Loads documents from various file formats."""

    def load_document(self, file_path: str) -> str:
        """
        Load a document and return its text content.

        Args:
            file_path: Path to the document file

        Returns:
            Extracted text content from the document
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_extension = os.path.splitext(file_path)[1].lower()

        if file_extension == '.pdf':
            return self._load_pdf(file_path)
        elif file_extension == '.docx':
            return self._load_docx(file_path)
        elif file_extension in ['.txt', '.md']:
            return self._load_text(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")

    def _load_pdf(self, file_path: str) -> str:
        """Load text from a PDF file."""
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text

    def _load_docx(self, file_path: str) -> str:
        """Load text from a DOCX file."""
        doc = Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text

    def _load_text(self, file_path: str) -> str:
        """Load text from a plain text file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
