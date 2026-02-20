# RAG_Pipeline/__init__.py

"""
RAG Pipeline Package
A professional modular system for PDF ingestion and Llama-3.3 querying.
"""

from .query_engine import RAGEngine
from .ingestion import DoclingParser
from .database import VectorDB
from .models import ModelManager
from .config import CHUNK_SIZE, CHUNK_OVERLAP

# Define what is accessible when someone uses: from RAG_Pipeline import *
__all__ = [
    "RAGEngine",
    "DoclingParser",
    "VectorDB",
    "ModelManager",
    "CHUNK_SIZE",
    "CHUNK_OVERLAP"
]

__version__ = "1.0.0"
