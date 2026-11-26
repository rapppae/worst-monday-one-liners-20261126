"""Entry for make.fun bounty "Worst Monday One-Liners".
Entry text (revised v2): Monday: my standup notes were ready, my motivation was still in staging, and my coffee filed a PTO request for the whole week.
Limit: 140 characters. No trailing newline is written.
"""
import os
ENTRY = "Monday: my standup notes were ready, my motivation was still in staging, and my coffee filed a PTO request for the whole week."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
