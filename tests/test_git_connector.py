# test_git_connector.txt
from backend.git_connector import fetch_pull_request

def test_fetch():
    diff = fetch_pull_request("https://github.com/octocat/Hello-World", 1)
    assert diff is not None
