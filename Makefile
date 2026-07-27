# Makefile

# Makefile for SIAGA Platform

PYTHON ?= python3
PIP ?= $(PYTHON) -m pip

.PHONY: help install format lint test run

help: ## Show this help message
	@echo "Makefile commands:"
	@echo "  install   - Install project dependencies"
	@echo "  format    - Format code with Black and Ruff"
	@echo "  lint      - Run linters and type checks"
	@echo "  test      - Run tests"
	@echo "  run       - Run the application"

install: ## Install dependencies
	$(PIP) install --upgrade pip
	$(PIP) install -e '.[dev]'

format: ## Format source files
	$(PYTHON) -m ruff check --fix .
	$(PYTHON) -m black .

lint: ## Run linters and type checks
	$(PYTHON) -m ruff check .
	$(PYTHON) -m black --check .
	$(PYTHON) -m mypy backend packages

test: ## Run tests
	$(PYTHON) -m pytest

run: ## Run the application
	$(PYTHON) -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload