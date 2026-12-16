#!/usr/bin/env python3
"""Print the report appendix by copying the input files verbatim.

Usage: build_appendix.py LIST.md EVALUATION.md FINDINGS.md

The project header of each file is dropped and headings are pushed two levels
down. Tables, links and quotes are not changed. Appendix D lists every URL once.
"""
import re
import sys

TITLES = [
    "## Phụ lục A. Danh sách đối thủ đầy đủ",
    "## Phụ lục B. So sánh đầy đủ: tổng quan, tính năng, giá, review",
    "## Phụ lục C. Findings, feature list và câu hỏi mở đầy đủ",
]


def body(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    # Drop the "# Title / Type / Last Updated / ---" header if present.
    for i, line in enumerate(lines[:10]):
        if line.strip() == "---":
            lines = lines[i + 1:]
            break
    out = []
    for line in lines:
        m = re.match(r"(#{1,6}) (.*)", line)
        if m:
            line = "#" * min(len(m.group(1)) + 2, 6) + " " + m.group(2)
        out.append(line)
    return "\n".join(out).strip()


def main(paths):
    if len(paths) != 3:
        sys.exit(__doc__)
    urls = []
    for title, path in zip(TITLES, paths):
        text = body(path)
        print(f"{title}\n\n{text}\n")
        for url in re.findall(r"\]\((https?://[^)\s]+)\)", text):
            if url not in urls:
                urls.append(url)
    print("## Phụ lục D. Link nguồn\n")
    for url in urls:
        print(f"- {url}")


if __name__ == "__main__":
    main(sys.argv[1:])
