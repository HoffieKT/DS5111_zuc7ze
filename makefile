ENV = env
PYTHON = $(ENV)/bin/python3
PIP = $(ENV)/bin/pip

default:
	@cat Makefile

env:
	python3 -m venv $(ENV)
	$(PIP) install --upgrade pip

update: env
	$(PIP) install -r requirements.txt

lint:
	$(PYTHON) -m pylint bin/ tests/

test:
	$(PYTHON) -m pytest -vv tests/

run:
	$(PYTHON) enrich_transcripts.py

test_enrich:
	cat mock_transcripts.jsonl | $(PYTHON) -u enrich_transcripts.py | $(PYTHON) validate_schema.py

.PHONY: load
load:
	@echo "Initiating Cloud Data Warehouse Synchronizer Node..."
	cat mock_transcripts.jsonl | $(PYTHON) bin/load_snowflake.py
