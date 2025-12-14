# GitGrade – AI GitHub Repository Evaluator

GitGrade is an AI-powered system that evaluates GitHub repositories and converts them into a meaningful score, summary, and personalized roadmap.

## Features
- GitHub repository analysis
- Code quality & structure evaluation
- Documentation & test detection
- AI-generated feedback & roadmap

## Tech Stack
- FastAPI
- GitHub API
- OpenAI
- HTML + JavaScript

## How It Works
1. User submits GitHub repo URL
2. Backend fetches repository data
3. Metrics are analyzed
4. AI generates feedback

## Running the Project
```bash
uvicorn main:app --reload
