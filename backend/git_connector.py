# git_connector.txt
import requests

def fetch_pull_request(repo_url, pr_number):
    """Fetch PR diff from GitHub"""
    api_url = repo_url.replace("https://github.com", "https://api.github.com/repos")
    pr_api = f"{api_url}/pulls/{pr_number}"
    headers = {"Accept": "application/vnd.github.v3.diff"}
    r = requests.get(pr_api, headers=headers)
    if r.status_code == 200:
        return r.text
    else:
        return ""
