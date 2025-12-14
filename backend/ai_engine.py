import os
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

genai.configure(api_key=os.getenv("AIzaSyAJCIXjFMAYuNVIlBiH4ckCnYJmaSQy8W8"))

def fallback_response(repo_data, score):
    summary = (
        "This repository shows a basic project structure with some good practices, "
        "but there is room for improvement in testing, documentation, and consistency."
    )

    roadmap = []

    if not repo_data["readme"]:
        roadmap.append("Add a detailed README with setup and usage instructions")

    if not repo_data["tests"]:
        roadmap.append("Introduce unit tests to improve code reliability")

    if repo_data["commits"] < 10:
        roadmap.append("Commit code more frequently with meaningful messages")

    roadmap.append("Refactor code for better readability and maintainability")
    roadmap.append("Add CI/CD using GitHub Actions")

    return summary, roadmap


def generate_summary_and_roadmap(repo_data, score):
    prompt = f"""
You are a senior software engineer mentoring a student.

Analyze the repository ONLY using the information below.
Do not assume or invent anything.

Repository Metrics:
- Total Files: {repo_data['files']}
- Languages Used: {', '.join(repo_data['languages'])}
- Total Commits: {repo_data['commits']}
- README Present: {'Yes' if repo_data['readme'] else 'No'}
- Tests Present: {'Yes' if repo_data['tests'] else 'No'}
- Final Score: {score}/100

Tasks:
1. Write a short honest evaluation summary (2–3 lines).
2. Provide a personalized improvement roadmap as bullet points.
"""

    try:
        model = genai.GenerativeModel("models/gemini-1.5-flash")
        response = model.generate_content(prompt)
        text = response.text.strip()

        if "Roadmap" in text:
            summary, roadmap = text.split("Roadmap", 1)
            roadmap_lines = roadmap.split("\n")
        else:
            summary = text
            roadmap_lines = []

        roadmap = [line.strip("-• ") for line in roadmap_lines if line.strip()]
        return summary.strip(), roadmap

    except ResourceExhausted:
        # 🔥 Gemini quota exceeded → fallback
        return fallback_response(repo_data, score)

    except Exception as e:
        # 🔥 Any other AI failure → fallback
        return fallback_response(repo_data, score)
