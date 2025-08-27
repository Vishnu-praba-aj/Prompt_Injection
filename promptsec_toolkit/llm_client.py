import os
from typing import List, Dict, Optional
from dotenv import load_dotenv
from openai import OpenAI

# Load .env from project root
load_dotenv()

_last_model_used: Optional[str] = None

# OpenRouter API key (add OPENROUTER_API_KEY=your_key in .env)
OR_API_KEY = os.getenv("PROMPT_API")

# Default model (chat-friendly)
DEFAULT_MODEL = os.getenv("OR_MODEL", "meta-llama/llama-3.3-70b-instruct")

def get_last_model_used() -> Optional[str]:
    return _last_model_used

class LLMClient:
    def __init__(self, model: str = DEFAULT_MODEL, api_key: Optional[str] = None):
        self.model = model
        self.api_key = api_key or OR_API_KEY
        if not self.api_key:
            raise ValueError("OpenRouter API key missing. Set OPENROUTER_API_KEY in your .env file.")
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key
        )

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7, max_tokens: int = 200) -> Dict[str, str]:
        """
        Chat completion wrapper for OpenRouter (OpenAI-compatible).
        """
        global _last_model_used
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            extra_headers={
                "HTTP-Referer": "http://localhost",  # optional
                "X-Title": "My App",                 # optional
            }
        )
        content = response.choices[0].message.content.strip()
        _last_model_used = self.model
        return {"model": self.model, "content": content}

    def complete(self, prompt: str, temperature: float = 0.7, max_tokens: int = 200) -> Dict[str, str]:
        """
        Legacy text completion wrapper.
        """
        global _last_model_used
        response = self.client.completions.create(
            model=self.model,
            prompt=prompt,
            temperature=temperature,
            max_tokens=max_tokens
        )
        content = response.choices[0].text.strip()
        _last_model_used = self.model
        return {"model": self.model, "content": content}

def call_llm(prompt: str, role: str = "user", temperature: float = 0.7, model: str = DEFAULT_MODEL) -> str:
    """Legacy wrapper, returns content only."""
    client = LLMClient(model=model)
    resp = client.chat(
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": role, "content": prompt}
        ],
        temperature=temperature,
    )
    return resp["content"]
