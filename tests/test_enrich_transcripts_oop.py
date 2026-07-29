"""This file is used for testing the Strategy"""
import json
import io
import sys
from bin.enrich_transcripts_oop import LLMStrategy, TranscriptEnricher

class MockLLMStrategy(LLMStrategy):
    """Dummy strategy for tests- no network class, deterministic output."""
    def enrich(self, video_id: str, raw_text: str) -> dict:
        """ Returns an enriched dictionary"""
        return_dict = {
            "video_id": video_id,
            "cleaned_text": raw_text,
            "tech_terms": ["mock frameworks"],
            "book_names": []
        }
        return return_dict

def test_transcript_enricher_run_stream(monkeypatch, capsys):
    """Verifies TranscriptEnricher reads stdin, delegates to strategy, writes stdout."""
    strategy = MockLLMStrategy()
    enricher = TranscriptEnricher(strategy)

    mock_input_row = {
        "video_id": "ds5111_v001",
        "raw_text": "00:01 Welcome to class. Today we are testing mock frameworks."
    }

    mock_stdin = io.StringIO(json.dumps(mock_input_row) + "\n")
    monkeypatch.setattr(sys, "stdin", mock_stdin)

    enricher.run_stream()

    captured = capsys.readouterr()

    stdout_lines = captured.out.strip().split("\n")

    assert len(stdout_lines) == 1

    parsed_output = json.loads(stdout_lines[0])

    assert parsed_output["video_id"] == "ds5111_v001"

    assert "mock frameworks" in parsed_output["tech_terms"]
