# ai_feedback.txt
def generate_feedback(review):
    """Add human-readable suggestions"""
    feedback_msgs = []
    for item in review:
        feedback_msgs.append(f"Suggestion: {item}")
    if not feedback_msgs:
        feedback_msgs.append("All good. No issues detected!")
    return feedback_msgs
