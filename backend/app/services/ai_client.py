import os
import httpx

API_KEY = os.getenv('GENAI_API_KEY')
API_URL = os.getenv('GENAI_API_URL', 'https://api.openai.com/v1/chat/completions')

class AIClient:
    def __init__(self, api_key=API_KEY):
        self.api_key = api_key

    async def _call(self, prompt: str):
        if not self.api_key:
            # return a safe mock response for local dev
            return f"[mocked AI response]\n\n{prompt[:400]}"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 300
        }
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.post(API_URL, json=payload, headers=headers)
            r.raise_for_status()
            data = r.json()
            return data['choices'][0]['message']['content']

    async def summarize(self, context: str):
        prompt = f"Summarize the following note concisely:\n\n{context}"
        return await self._call(prompt)

    async def generate_todos(self, context: str):
        prompt = f"From the following note, extract up to 6 actionable todo items, numbered:\n\n{context}"
        return await self._call(prompt)

    async def generic(self, context: str):
        prompt = f"Provide helpful output for:\n\n{context}"
        return await self._call(prompt)
