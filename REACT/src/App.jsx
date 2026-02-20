import React, { useState } from 'react';
import UploadButton from './components/UploadButton.jsx';
import ChatBox from './components/Chatbox.jsx';
import './App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [fileName, setFileName] = useState("");
  const [status, setStatus] = useState("idle");
  // 1. ADD STATE: Tracks the unique hash ID returned by the backend
  const [collectionId, setCollectionId] = useState(null);

  const handleFileSelect = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setFileName(file.name);
    setStatus("uploading");
    
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://127.0.0.1:8000/api/upload', {
        method: 'POST',
        body: formData,
      });
      
      if (response.ok) {
        const data = await response.json();
        // 2. SAVE THE ID: Store the unique collection ID for this file
        setCollectionId(data.collection_id);
        setStatus("success");
        console.log("Successfully indexed. Collection ID:", data.collection_id);
      } else {
        setStatus("error");
      }
    } catch (error) {
      console.error("Upload failed:", error);
      setStatus("error");
    }
  };

  const handleSendMessage = async (query) => {
    // Prevent sending if no file is uploaded yet
    if (!collectionId) {
      setMessages((prev) => [...prev, { role: 'ai', text: "Please upload a PDF first!" }]);
      return;
    }

    setMessages((prev) => [...prev, { role: 'user', text: query }]);
    
    try {
      const response = await fetch('http://127.0.0.1:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        // 3. UPDATE CHAT: Send both the question and the specific collection ID
        body: JSON.stringify({ 
          question: query,
          collection_id: collectionId 
        }),
      });
      
      const data = await response.json();
      setMessages((prev) => [...prev, { role: 'ai', text: data.answer }]);
    } catch (error) {
      setMessages((prev) => [...prev, { role: 'ai', text: "Backend unreachable." }]);
    }
  };

  return (
    <div className="app-container">
      <header className="main-header">
        <h1 className="title">DocuSense AI 🧠</h1>
      </header>
      
      <main className="dashboard-layout">
        <section className="left-panel">
          <UploadButton onFileSelect={handleFileSelect} status={status} />
          {fileName && (
            <div className="file-pill">
              <span>📄 {fileName}</span>
            </div>
          )}
        </section>

        <section className="right-panel">
          <ChatBox messages={messages} onSendMessage={handleSendMessage} />
        </section>
      </main>
    </div>
  );
}

export default App;
