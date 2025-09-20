# test_diff_parser.txt
from backend.diff_parser import parse_diff

def test_parse_diff():
    sample_diff = "diff --git a/file.txt b/file.txt\n+print('Hello')"
    changes = parse_diff(sample_diff)
    assert changes[0][0] == "file.txt"
