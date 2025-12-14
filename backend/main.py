from fastapi import FastAPI
from analyzer import analyze_repo
from scorer import calculate_score
from ai_engine import generate_summary_and_roadmap

app = FastAPI(title="GitGrade API")

@app.get("/analyze")
def analyze(repo_url: str):
    repo_data = analyze_repo(repo_url)
    score = calculate_score(repo_data)
    summary, roadmap = generate_summary_and_roadmap(repo_data, score)

    return {
        "score": score,
        "summary": summary,
        "roadmap": roadmap
    }
