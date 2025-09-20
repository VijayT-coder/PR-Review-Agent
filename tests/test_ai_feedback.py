# test_ai_feedback.txt
from backend.ai_feedback import generate_feedback

def test_feedback():
    review = ["file.txt: contains TODO"]
    fb = generate_feedback(review)
    assert "Suggestion" in fb[0]
