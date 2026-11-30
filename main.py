import os

ENTRY = "I tried to leave for the gym, but my bed filed a restraining order and the judge sided with the blanket."

def main():
    # Gate guard: entry must be 1-200 chars, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry length out of gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
