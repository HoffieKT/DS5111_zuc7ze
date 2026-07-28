"""Enrichment strategies for transcript pipline (Strategy Pattern)."""
from abc import ABC, abstractmethod

class LLMStrategy(ABC):
    """Abstract contract for LLM-based transcript enrichment strategies."""
    @abstractmethod
    def enrich(self, video_id: str, raw_text: str) -> dict:
        """Must accept a video_id and raw transcript text, and return a dict
        matching the enrichment schema (video_id, cleaned_text, tech_terms, book_names)."""
