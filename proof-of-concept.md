# Proof of Concept - Plagiarism & AI-Content Detector

## Idea Reference
- Number: 8
- Title: Plagiarism & AI-Content Detector
- Description: Scans text to determine the likelihood of being GPT-generated.

## PoC Scope
- Flask service bootstrapped and runnable
- Health/info endpoint implemented (`GET /`)
- Minimal interaction endpoint implemented (`POST /poc`)

## Run Evidence (to capture)
```bash
python app.py
curl http://localhost:5000/
curl -X POST http://localhost:5000/poc -H "Content-Type: application/json" -d '{"hello": "world"}'
```

## Metadata
- Generated UTC: 2026-03-24T15:16:54.191675+00:00
- Status: Initial MVP scaffold complete
