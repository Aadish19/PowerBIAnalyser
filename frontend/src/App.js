// frontend/src/App.js
import { useState } from 'react';
import FileUpload from './components/FileUpload';
import Results from './components/results';
import AISettings from './components/AISettings';

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [aiSettings, setAISettings] = useState({
    provider: 'gemini'
  });

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">Power BI AI Assistant</h1>
      
      <div className="grid grid-cols-1 gap-4">
        <AISettings onSettingsChange={setAISettings} />
        <FileUpload 
          setResults={setResults} 
          setLoading={setLoading} 
          setError={setError}
          aiSettings={aiSettings}
        />
        {loading && <div>Processing...</div>}
        {error && <div className="text-red-500">{error}</div>}
        {results && <Results results={results} />}
      </div>
    </div>
  );
}

export default App;



