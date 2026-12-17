#!/usr/bin/env python3
"""Write one reply that ends any group-chat argument.

Second draft: forget ruling on who is right. Every group chat has
silent lurkers, and the moment arguers remember those lurkers exist --
and might be screenshotting -- typing the next message stops feeling
like winning and starts feeling like testifying. Deadpan, specific to
group chats, and nobody wants to be the next exhibit.
"""

import os

ENTRY = (
    "Attention: the lurkers are screenshotting. "
    "This is no longer an argument; it's evidence."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
