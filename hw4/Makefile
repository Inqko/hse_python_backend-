PYTHON := .venv/bin/python

.PHONY: install run test

install:
	python3 -m venv .venv
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) server.py

test:
	$(PYTHON) -m pytest -v
