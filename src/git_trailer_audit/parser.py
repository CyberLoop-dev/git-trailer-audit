from __future__ import annotations

import re
from collections import Counter

TRAILER = re.compile(r"^([A-Za-z0-9][A-Za-z0-9-]*):[ \\t]*(.*)$")
TRAILER_LIKE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*\\s*:")


def parse_trailers(message: str) -> dict:
    """Parse the final non-empty paragraph as trailers; never modifies input."""
    lines = message.replace("\\r\\n", "\\n").replace("\\r", "\\n").split("\\n")
    end = len(lines)
    while end and not lines[end - 1].strip():
        end -= 1
    start = end
    while start and lines[start - 1].strip():
        start -= 1
    block = lines[start:end]
    trailers = []
    malformed = []
    current = None
    for number, line in enumerate(block, start=start + 1):
        match = TRAILER.match(line)
        if match:
            current = {"key": match.group(1), "value": match.group(2).strip(), "line": number}
            trailers.append(current)
        elif line[:1].isspace() and current is not None:
            current["value"] += ("\\n" if current["value"] else "") + line.strip()
        elif TRAILER_LIKE.match(line) or trailers:
            malformed.append({"line": number, "text": line})
    counts = Counter(t["key"].lower() for t in trailers)
    duplicates = sorted(k for k, count in counts.items() if count > 1 and k in {"signed-off-by", "co-authored-by"})
    return {"trailers": trailers, "duplicates": duplicates, "malformed": malformed, "block_found": bool(trailers)}
