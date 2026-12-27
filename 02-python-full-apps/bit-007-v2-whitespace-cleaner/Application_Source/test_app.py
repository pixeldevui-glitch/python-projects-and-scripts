import json
from cleaner import inspect_and_clean

broken = '{"version":\u200b 2027,\u00a0"ready": true}'
marked, clean = inspect_and_clean(broken)
assert "[ZWSP]" in marked and "[NBSP]" in marked
parsed = json.loads(clean)
assert parsed["version"] == 2027 and parsed["ready"] is True
print("PASS: Invisible Unicode bugs exposed and cleaned cleanly.")
