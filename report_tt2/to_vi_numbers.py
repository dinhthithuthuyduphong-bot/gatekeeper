"""Convert the paper's numbers.tex (decimal point) to Vietnamese decimal comma.

Usage: python to_vi_numbers.py <paper/numbers.tex> <out numbers.tex>
Only decimal points between digits change; version strings with two or more dots (e.g. 2.4.6)
are left unchanged. A body that is exactly "yes" or "no" becomes "có" or "không".
"""

import re
import sys

VERSION = re.compile(r"\d+\.\d+\.\d+")
DEC = re.compile(r"(?<=\d)\.(?=\d)")


YESNO = {"yes": "có", "no": "không"}


def convert(body: str) -> str:
    if body in YESNO:
        return YESNO[body]
    if VERSION.search(body):
        return body
    return DEC.sub("{,}", body)


def main(src: str, dst: str) -> None:
    out = []
    for line in open(src, encoding="utf-8"):
        m = re.match(r"(\\newcommand\{\\\w+\}\{)(.*)(\}\s*)$", line)
        out.append(m.group(1) + convert(m.group(2)) + m.group(3) if m else line)
    open(dst, "w", encoding="utf-8").write("".join(out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
