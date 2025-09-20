# diff_parser.txt
def parse_diff(diff_text):
    """Extract file changes from diff"""
    changes = []
    current_file = None
    for line in diff_text.splitlines():
        if line.startswith("diff --git"):
            parts = line.split(" ")
            current_file = parts[-1].replace("b/", "")
        elif line.startswith("+") and not line.startswith("+++"):
            if current_file:
                changes.append((current_file, line[1:]))
    return changes
