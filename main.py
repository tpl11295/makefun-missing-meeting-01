# The Funniest Excuse for Missing a Meeting — reversal mechanism.
# Not an apology, not a traffic cliché: the meeting itself is blamed for
# ignoring the employee first. The punchline lands on the concrete detail
# ("my last three emails") and on the voice — something a real employee
# would most enjoy getting away with saying to their boss.
# Gate check: one sentence, 19 words (<=20), 92 chars (1-150).
import os

TEXT = "I didn't forget the meeting \u2014 I just gave it the same priority it gave my last three emails."

assert TEXT.count(".") == 1, "entry must be a single sentence"
assert "!" not in TEXT and "?" not in TEXT, "entry must be a single sentence"
assert len(TEXT.split()) <= 20, f"entry must be <=20 words, got {len(TEXT.split())}"
assert 1 <= len(TEXT) <= 150, f"entry must be 1-150 chars, got {len(TEXT)}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars, {len(TEXT.split())} words")
