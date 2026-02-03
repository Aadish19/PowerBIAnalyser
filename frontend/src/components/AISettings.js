// frontend/src/components/AISettings.js
import React, { useState } from 'react';

function AISettings({ onSettingsChange }) {
  const [provider, setProvider] = useState('gemini');

  const handleProviderChange = (e) => {
    const newProvider = e.target.value;
    setProvider(newProvider);
    onSettingsChange({ provider: newProvider });
  };

  return (
    <div className="border p-4 rounded mb-4">
      <h2 className="text-lg font-semibold mb-2">AI Provider Settings</h2>
      <div className="flex flex-col gap-4">
        <div>
          <label className="block mb-1">Select AI Provider:</label>
          <select 
            value={provider}
            onChange={handleProviderChange}
            className="border p-2 rounded w-full"
          >
            <option value="gemini">Google Gemini</option>
            <option value="openai">OpenAI</option>
          </select>
        </div>
        <p className="text-sm text-gray-600">
          Using configured API key from environment settings
        </p>
      </div>
    </div>
  );
}

export default AISettings;