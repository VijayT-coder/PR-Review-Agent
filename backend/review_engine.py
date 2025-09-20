# review_engine.txt
def analyze_changes(changes):
    """Simple code analysis"""
    feedback = []
    for file, line in changes:
        if "TODO" in line:
            feedback.append(f"{file}: contains TODO")
        if "print(" in line:
            feedback.append(f"{file}: remove print statements before merge")
    return feedback
