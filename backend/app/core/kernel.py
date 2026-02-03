# backend/app/core/kernel.py
from openai import AsyncOpenAI
import google.generativeai as genai
from ..config import settings, AIProvider

class AIKernel:
    def __init__(self):
        self.provider = settings.AI_PROVIDER
        
        if self.provider == AIProvider.OPENAI:
            # Configure OpenAI
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = settings.OPENAI_MODEL
        else:
            # Configure Gemini
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
    
    async def complete(self, prompt: str) -> str:
        try:
            if self.provider == AIProvider.OPENAI:
                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.2
                )
                return response.choices[0].message.content
            else:
                # For Gemini
                response = self.model.generate_content(prompt)
                return response.text
                
        except Exception as e:
            return f"Error with {self.provider}: {str(e)}"

def initialize_kernel():
    return AIKernel()
    
    return kernel