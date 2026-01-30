# GitHub Issue Analyzer

## Overview
A backend service that fetches GitHub issues, caches them locally, and analyzes them using an LLM.

## Tech Stack
- Python
- Django + Django REST Framework
- SQLite
- OpenAI API

## How to Run
1. Clone repo
2. Create virtual environment
3. Install dependencies
4. Add OpenAI API key
5. Run server

## Storage Choice
I used SQLite because:
- Persistent local storage
- Handles larger datasets
- No additional setup
- Supports querying

## API Endpoints

### POST /scan
Fetches and caches open GitHub issues.

### POST /analyze
Analyzes cached issues using LLM.

## Prompts Used (AI Tools)

### Development Prompts
- "Design Django API for GitHub issue caching"
- "Create Django model for GitHub issues"
- "Handle GitHub pagination in Django"

### LLM Analysis Prompt
- "Analyze the following GitHub issues and identify patterns and priorities"
