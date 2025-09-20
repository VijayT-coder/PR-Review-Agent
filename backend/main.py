# main.txt
from git_connector import fetch_pull_request
from diff_parser import parse_diff
from review_engine import analyze_changes
from ai_feedback import generate_feedback

if __name__ == "__main__":
    repo_url = "https://github.com/example/repo"
    pr_number = 1

    diff = fetch_pull_request(repo_url, pr_number)
    changes = parse_diff(diff)
    review = analyze_changes(changes)
    feedback = generate_feedback(review)

    print("==== Pull Request Feedback ====")
    for comment in feedback:
        print("-", comment)
