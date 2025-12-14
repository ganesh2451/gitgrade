import os
from github_utils import clone_repo

def analyze_repo(repo_url):
    path = clone_repo(repo_url)

    file_count = 0
    has_readme = False
    has_tests = False
    languages = set()
    commits = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            file_count += 1
            if file.lower().startswith("readme"):
                has_readme = True
            if "test" in root.lower():
                has_tests = True
            if file.endswith(".py"):
                languages.add("Python")
            if file.endswith(".js"):
                languages.add("JavaScript")

    # commit count
    try:
        import git
        repo = git.Repo(path)
        commits = sum(1 for _ in repo.iter_commits())
    except:
        commits = 0

    return {
        "files": file_count,
        "readme": has_readme,
        "tests": has_tests,
        "languages": list(languages),
        "commits": commits
    }
