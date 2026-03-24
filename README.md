# Plagiarism & AI-Content Detector

## Overview
Scans text to determine the likelihood of being GPT-generated.

## Tech Stack
- Python 3
- Flask

## Quick Start
1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Open `http://localhost:5000/`.

## Endpoints
- `GET /` - Service metadata and status.
- `POST /poc` - Minimal PoC payload endpoint.

## Proof of Concept
See [proof-of-concept.md](proof-of-concept.md) and [proof/demo-output.txt](proof/demo-output.txt).
