import json
from typing import Any

import httpx

from app.core.config import get_settings


class OllamaClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def generate(self, prompt: str, fallback: dict[str, Any] | None = None) -> dict[str, Any]:
        payload = {
            "model": self.settings.ollama_model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
        }
        try:
            async with httpx.AsyncClient(timeout=45) as client:
                response = await client.post(f"{self.settings.ollama_url}/api/generate", json=payload)
                response.raise_for_status()
                raw = response.json().get("response", "{}")
                return json.loads(raw)
        except (httpx.HTTPError, json.JSONDecodeError, KeyError):
            return fallback or {
                "summary": "Ollama is not available, so a local rule-based simulation was used.",
                "source": "fallback",
            }


ollama_client = OllamaClient()
