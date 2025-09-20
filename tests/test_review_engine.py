# test_review_engine.txt
from backend.review_engine import analyze_changes

def test_analyze():
    changes = [("file.txt", "print('Hello')")]
    review = analyze_changes(changes)
    assert "print" in review[0]
