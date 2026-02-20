import React from 'react';

function UploadButton({ onFileSelect, status }) {
  // Helper to click the hidden file input
  const triggerFileInput = () => {
    document.getElementById('pdf-upload').click();
  };

  return (
    <div className="upload-view">
      <h1 className="title">Chat with any PDF document</h1>
      
      <div className="upload-box" onClick={triggerFileInput}>
        <p className="button-text">
          {status === "uploading" ? "Processing..." : "Get Started"}
        </p>
        <p className="button-subtext">Upload your PDF</p>
      </div>

      {/* Hidden HTML Input */}
      <input 
        type="file" 
        id="pdf-upload" 
        accept=".pdf" 
        style={{ display: 'none' }} 
        onChange={onFileSelect} 
      />
    </div>
  );
}

export default UploadButton;