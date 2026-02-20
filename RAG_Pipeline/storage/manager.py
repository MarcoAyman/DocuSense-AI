# RAG_Pipeline/storage/manager.py
import chromadb
from chromadb.errors import NotFoundError
import hashlib
import os

class StorageManager:
    """
    Manages ChromaDB collections using content-based hashing.
    Ensures that identical files share the same vector store, preventing duplicates.
    """
    def __init__(self, db_path="./chroma_db"):
        # Initialize persistent client once
        print(f"📦 Storage Manager: Connecting to ChromaDB at {db_path}...")
        self.client = chromadb.PersistentClient(path=db_path)

    def _generate_file_hash(self, file_path: str) -> str:
        """
        Generates a secure MD5 hash of the file content.
        This serves as the unique ID for the document content.
        """
        hasher = hashlib.md5()
        with open(file_path, 'rb') as f:
            # Read in 8KB chunks to handle large files efficiently
            while chunk := f.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()

    def get_or_create_collection(self, file_path: str):
        """
        Retrieves an existing collection or creates a new one based on file hash.
        """
        file_hash = self._generate_file_hash(file_path)
        collection_id = f"doc_{file_hash}"
        
        try:
            # Try to fetch existing collection
            collection = self.client.get_collection(name=collection_id)
            # If it exists and has data, we return it
            if collection.count() > 0:
                print(f"✅ Found existing index for hash: {file_hash}")
                return collection, False, collection_id
        except (ValueError, NotFoundError): 
            # This block runs if the collection doesn't exist yet
            print(f"🆕 Creating new index for hash: {file_hash}")
            collection = self.client.create_collection(name=collection_id)
            return collection, True, collection_id

        # Edge case: Collection exists but is empty
        return collection, True, collection_id

    def get_collection_by_id(self, collection_id: str):
        """Retrieves an existing collection by its ID (hash) for querying."""
        try:
            return self.client.get_collection(name=collection_id)
        except (ValueError, NotFoundError):
            raise ValueError(f"Collection {collection_id} not found.")
