"""Enrichment strategies for transcript pipline (Strategy Pattern)."""
from abc import ABC, abstractmethod
from google import genai

class LLMStrategy(ABC):
    """Abstract contract for LLM-based transcript enrichment strategies."""
    @abstractmethod
    def enrich(self, video_id: str, raw_text: str) -> dict:
        """Must accept a video_id and raw transcript text, and return a dict
        matching the enrichment schema (video_id, cleaned_text, tech_terms, book_names)."""

class GeminiStrategy(LLMStrategy):
    """Concrete LLMStrategy that delegates enrichment to Google's Gemini API."""

    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("Missing Gemini API key.")

        self.client = genai.Client(api_key=api_key)

    def enrich(self, video_id: str, raw_text: str) -> dict:
        # YOUR CODE HERE — build prompt, call client.models.generate_content,
        # parse response.text, return dict matching the schema
        pass
