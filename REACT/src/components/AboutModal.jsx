import React from 'react';
import './AboutModal.css';

const AboutModal = ({ isOpen, onClose }) => {
  if (!isOpen) return null;

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <button className="close-button" onClick={onClose}>&times;</button>
        <h2>About DocuSense AI 🧠</h2>
        <p>
          DocuSense AI is an advanced RAG (Retrieval-Augmented Generation) 
          system designed to turn static PDFs into interactive knowledge bases.
        </p>
        <div className="tech-stack">
          <h3>The Tech Stack:</h3>
          <ul>
            <li><strong>Docling:</strong> High-fidelity document parsing.</li>
            <li><strong>LlamaIndex:</strong> Orchestration of the RAG pipeline.</li>
            <li><strong>ChromaDB:</strong> Vector storage for semantic search.</li>
            <li><strong>Groq (Llama-3.3):</strong> Blazing-fast inference.</li>
            <li><strong>FastAPI:</strong> High-performance backend.</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default AboutModal;