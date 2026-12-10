"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes the one-line rewrite of an expired-session notice to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and asserts it is
byte-exact, inside the 1-199 character gate, and has no trailing newline.
"""

import os

LINE = "Your session expired mid-sentence, ate your three-hour essay, your cart, and the password you reset twice — the login screen remembers none of it, yet still wants you back."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "entry.txt does not match the final line"
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 character gate"
    assert "\n" not in LINE, "line must be a single line with no newline"
    assert LINE.count("—") == 1, "exactly one em-dash before the twist"
    assert LINE.endswith("back."), "twist must land on the last word"
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
