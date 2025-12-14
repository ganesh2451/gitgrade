import git
import tempfile
import os

def clone_repo(repo_url):
    temp_dir = tempfile.mkdtemp(prefix="gitgrade_")
    git.Repo.clone_from(repo_url, temp_dir)
    return temp_dir
