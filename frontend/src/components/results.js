// frontend/src/components/Results.js
import React from 'react';

function Results({ results }) {
  if (!results) {
    return null; // Don't render anything if there are no results yet
  }

  const hasError = results.status === 'error';
  const analysisText = results.analysis ? results.analysis.toString() : (results.error || 'No analysis available.');

  return (
    <div className="container mt-5">
      <div className="row justify-content-center">
        <div className="col-lg-8">
          <div className="card shadow-lg border-0 rounded-lg">
            <div className="card-header bg-primary text-white text-center">
              <h2 className="card-title mb-0">Analysis Results</h2>
            </div>
            <div className="card-body">
              <div 
                className={`alert ${hasError ? 'alert-danger' : 'alert-info'}`}
              >
                <pre className="mb-0" style={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace' }}>
                  {analysisText}
                </pre>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Results;