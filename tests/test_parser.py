from git_trailer_audit.parser import parse_trailers


def test_reads_final_trailer_block_and_continuation():
    result = parse_trailers("Subject\\n\\nSigned-off-by: Ada <a@example.com>\\n note")
    assert len(result["trailers"]) == 1
    assert result["trailers"][0]["value"].endswith("note")


def test_detects_duplicate_signoffs():
    result = parse_trailers("Subject\\n\\nSigned-off-by: A\\nSigned-off-by: B")
    assert result["duplicates"] == ["signed-off-by"]
