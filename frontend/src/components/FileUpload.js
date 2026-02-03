// frontend/src/components/FileUpload.js
import React, { useState } from 'react';

function FileUpload({ setResults, setLoading, setError, aiSettings }) {
  const [file, setFile] = useState(null);
  const [prompt, setPrompt] = useState(
    `You are an expert Power BI analyst. Analyze the provided Json structure which contains information
    about my project dataset. Provide detailed, actionable insights. Focus on:
1. Data model optimization
2. Relationship analysis
3. Measure efficiency
4. Visualization best practices
5. Performance improvement suggestions`
  );

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const handleSubmit = async () => {
    if (!file) {
      setError("Please select a file first.");
      return;
    }

    const formData = new FormData();
    formData.append('file', file);
    formData.append('prompt', prompt);
    formData.append('ai_provider', aiSettings.provider);
    formData.append('filename', file.name);

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await fetch('http://localhost:8000/api/analyze', {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Upload failed');
      }

      const data = await response.json();
      setResults(data);
      if (data.status !== 'error') {
        setError('Upload Successful!'); // Show success message
      } else {
        setError(data.error);
      }
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mt-4">
      <div className="card">
        <div className="card-body">
          <h2 className="card-title mb-4">Step 1: Upload JSON File</h2>
          <div className="mb-3">
            <input
              type="file"
              accept=".json"
              onChange={handleFileChange}
              className="form-control"
            />
          </div>

          {file && (
            <>
              <h2 className="card-title mt-4 mb-3">Step 2: Enter Your Prompt</h2>
              <div className="mb-3">
                <textarea
                  className="form-control"
                  rows="4"
                  value={prompt}
                  onChange={(e) => setPrompt(e.target.value)}
                />
              </div>

              <h2 className="card-title mt-4 mb-3">Step 3: Submit for Analysis</h2>
              <div className="d-grid">
                <button
                  onClick={handleSubmit}
                  className="btn btn-primary"
                  disabled={!file}
                >
                  Analyze
                </button>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}

export default FileUpload;