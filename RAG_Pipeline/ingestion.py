# RAG_Pipeline/ingestion.py
from docling.document_converter import DocumentConverter
from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter
from RAG_Pipeline.config import CHUNK_SIZE, CHUNK_OVERLAP # Import from your new config

class DoclingParser:
    """
    Handles the conversion and chunking of PDF files using Docling and SentenceSplitter.
    """
    
    def __init__(self):
        # Initialize the Docling converter
        self.converter = DocumentConverter()
        
        # Initialize the splitter using your config values
        self.splitter = SentenceSplitter(
            chunk_size=CHUNK_SIZE, 
            chunk_overlap=CHUNK_OVERLAP
        )

    def load_pdf(self, file_path: str):
        """
        Parses a PDF file and returns a list of chunked Nodes.
        """
        print(f"📄 Parsing PDF with Docling: {file_path}...")
        
        # 1. Convert the file using Docling
        docling_result = self.converter.convert(file_path)
        markdown_text = docling_result.document.export_to_markdown()
        
        # 2. Create the base LlamaIndex Document
        llama_document = Document(
            text=markdown_text,
            metadata={"filename": file_path.split("/")[-1]}
        )
        
        # 3. Transform the Document into Nodes (Chunks)
        # This is where your CHUNK_SIZE (512/1024) is applied
        nodes = self.splitter.get_nodes_from_documents([llama_document])
        
        print(f"✅ PDF Parsed and split into {len(nodes)} chunks.")
        return nodes # Returns chunked nodes instead of a single large document