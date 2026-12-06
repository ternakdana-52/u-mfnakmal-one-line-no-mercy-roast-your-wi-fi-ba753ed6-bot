import os

LINE = "My Wi-Fi has full bars and zero courage - it drops the moment I join a call, like it is allergic to me having a job."

# Gate: entry.txt must be UTF-8 text of 1 to 180 characters, not only white space.
assert 1 <= len(LINE) <= 180 and LINE.strip(), "line fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
