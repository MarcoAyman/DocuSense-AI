# RAG_Pipeline/query_engine.py
import os
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from RAG_Pipeline.storage.manager import StorageManager
from RAG_Pipeline.ingestion import DoclingParser
from RAG_Pipeline.models import ModelManager

class RAGEngine:
    def __init__(self):
        print("🚀 Initializing RAG Engine...")
        self.storage_manager = StorageManager()
        self.parser = DoclingParser()
        
        # Load models once
        self.embed_model = ModelManager.get_embedding_model()
        self.llm = ModelManager.get_llm()

    def ingest_file(self, file_path: str) -> str:
        """
        Ingests a file. If it already exists in DB, returns ID immediately.
        Returns: collection_id (str)
        """
        # 1. Get collection via Hash
        collection, is_new, collection_id = self.storage_manager.get_or_create_collection(file_path)

        # 2. Skip parsing if already indexed
        if not is_new:
            return collection_id

        # 3. Parse and Index (Only for new content)
        print(f"📄 Parsing new document: {os.path.basename(file_path)}")
        nodes = self.parser.load_pdf(file_path) # Assumes your DoclingParser returns nodes

        print(f"🚀 Indexing {len(nodes)} chunks into collection {collection_id}...")
        vector_store = ChromaVectorStore(chroma_collection=collection)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        
        # Create the index (this automatically saves to Chroma via vector_store)
        VectorStoreIndex(nodes, storage_context=storage_context, embed_model=self.embed_model)
        
        return collection_id

    def query(self, question: str, collection_id: str):
        """
        Queries the specific collection ID provided by the frontend.
        """
        print(f"🔍 Querying collection: {collection_id}")
        
        # 1. Load the specific collection
        collection = self.storage_manager.get_collection_by_id(collection_id)
        vector_store = ChromaVectorStore(chroma_collection=collection)
        
        # 2. Reconstruct Index from storage
        index = VectorStoreIndex.from_vector_store(
            vector_store, 
            embed_model=self.embed_model
        )
        
        # 3. Query using Llama-3.3
        query_engine = index.as_query_engine(llm=self.llm)
        response = query_engine.query(question)
        
        return str(response)
