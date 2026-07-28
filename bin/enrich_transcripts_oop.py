"""Enrichment strategies for transcript pipline (Strategy Pattern)."""
import sys
import json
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

class TranscriptEnricher:
    """Orchestrates the enrichment stream, delegating to an injected LLMStrategy."""

    def __init__(self, strategy: LLMStrategy):
        self.strategy = strategy

    def run_stream(self):
        """Stream processing framework reading line-by-line text inputs"""
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue

            try:
                payload = json.loads(line)
                video_id = payload["video_id"]
                raw_text = payload["raw_text"]
                result = self.strategy.enrich(video_id, raw_text)
                sys.stdout.write(json.dumps(result) + "\n")
                sys.stdout.flush()
            except Exception as e:
                sys.stderr.write(f"Failed to parse incoming JSON payload row: {str(e)}\n")
                sys.stderr.flush()
