import json
from typing import Dict, List, Any
from .kernel import initialize_kernel

class PBIAnalyzer:
    def __init__(self, kernel=None):
        self.kernel = kernel if kernel is not None else initialize_kernel()



    async def analyze_pbix(self, file_content: bytes, prompt: str, filename: str = None) -> dict:
        # Only accept JSON files for now
        if filename is not None and not filename.lower().endswith('.json'):
            return {"error": "Only JSON files are supported at this time.", "status": "error"}
        try:
            # Parse the JSON content and let AI analyze it directly
            json_data = json.loads(file_content.decode('utf-8'))
            # Remove all whitespace from the JSON string (compact form)
            compact_json_str = json.dumps(json_data, separators=(',', ':'))
            # Limit to first 2000 characters for API restriction (optional, adjust as needed)
            limited_json_str = compact_json_str[:2000]
            
            # Combine the prompt from the frontend with the JSON data
            analysis_prompt = f"{prompt}\n\nHere is the JSON data to analyze:\n{limited_json_str}"

            analysis = await self.kernel.complete(analysis_prompt)
            return {"analysis": analysis, "status": "success"}
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON format: {str(e)}", "status": "error"}
        except Exception as e:
            return {"error": str(e), "status": "error"}
