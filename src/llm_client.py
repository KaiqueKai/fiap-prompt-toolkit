import os
import requests
import time
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def __init__(self):
        self.host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3")
        self.url = f"{self.host}/api/chat"

    def chat(self, prompt: str, system: str = None, temp: float = 0.1, max_tokens: int = 500) -> dict:
        messages = []

        if system:
            messages.append({
                "role": "system",
                "content": system
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        payload = {
            "model": self.model,
            "messages": messages,
            "options": {
                "temperature": temp,
                "num_predict": max_tokens
            },
            "stream": False
        }

        start_time = time.time()

        try:
            response = requests.post(
                self.url,
                json=payload,
                timeout=60
            )

            response.raise_for_status()

            data = response.json()

            return {
                "resposta": data["message"]["content"],
                "tempo_ms": int((time.time() - start_time) * 1000)
            }

        except Exception as e:
            print(f"Erro na API Ollama: {e}")

            return {
                "resposta": "",
                "tempo_ms": 0
            }