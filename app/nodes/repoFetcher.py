import requests
from typing import Dict
from urllib.parse import urlparse

from dotenv import load_dotenv
import os

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
print("Using GitHub token:", bool(GITHUB_TOKEN))



def parse_github_url(repo_url: str):
    """
    Converts:
    https://github.com/owner/repo
    → owner, repo
    """
    path = urlparse(repo_url).path.strip("/")
    owner, repo = path.split("/")[:2]
    return owner, repo


def repo_fetcher_node(state: Dict) -> Dict:
    """
    Reads:
      - state["input"]["repo_url"]
      - state["input"]["branch"]

    Writes:
      - state["_raw_repo"]  (temporary internal data)
    """

    repo_url = state["input"]["repo_url"]
    branch = state["input"].get("branch", "main")

    owner, repo = parse_github_url(repo_url)

    base_url = "https://api.github.com"
    headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}"
    }


    # 1️⃣ Fetch repository metadata
    repo_meta_resp = requests.get(
        f"{base_url}/repos/{owner}/{repo}",
        headers=headers
    )
    repo_meta_resp.raise_for_status()
    repo_metadata = repo_meta_resp.json()

    # 2️⃣ Fetch branch info (to get commit SHA)
    branch_resp = requests.get(
        f"{base_url}/repos/{owner}/{repo}/branches/{branch}",
        headers=headers
    )
    branch_resp.raise_for_status()
    branch_data = branch_resp.json()
    commit_sha = branch_data["commit"]["sha"]

    # 3️⃣ Fetch full file tree
    tree_resp = requests.get(
        f"{base_url}/repos/{owner}/{repo}/git/trees/{commit_sha}",
        params={"recursive": "1"},
        headers=headers
    )
    tree_resp.raise_for_status()
    file_tree = tree_resp.json()
    

    # 4️⃣ Store raw repo data (NOT parsed yet)
    state["_raw_repo"] = {
        "metadata": repo_metadata,
        "branch": branch,
        "commit_sha": commit_sha,
        "tree": file_tree
    }

    return state
