import React, { useState } from 'react';

function ChatBox({ messages, onSendMessage }) {
  const [query, setQuery] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!query.trim()) return;
    onSendMessage(query);
    setQuery("");
  };

  return (
    <div className="chat-container">
      <h2 style={{ color: '#2d6a4f', fontSize: '1.5rem', marginBottom: '10px' }}>
        Ask your Question?
      </h2>
      
      {/* Scrollable conversation history */}
      <div className="chat-window">
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.role}`}>
            {msg.text}
          </div>
        ))}
      </div>
      
      {/* Big text area with button below it */}
      <form onSubmit={handleSubmit} className="chat-input-area">
        <textarea 
          value={query} 
          onChange={(e) => setQuery(e.target.value)} 
          placeholder="Type here..."
          className="chat-textarea"
        />
        <button type="submit" className="send-btn">Send</button>
      </form>
    </div>
  );
}

export default ChatBox;