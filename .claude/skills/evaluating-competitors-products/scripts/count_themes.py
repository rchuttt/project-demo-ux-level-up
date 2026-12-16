#!/usr/bin/env python3
"""Count review themes from review-coding.md so counts are computed, not estimated.

Input: a markdown file with a table whose columns are
  | Review | Stratum | Factor | Sentiment | Specific feature or detail |
where Review looks like `<competitor>-<platform>#R014`, Stratum is recent/low/high,
and Factor is a review factor or `none` (every sampled review needs at least one row).

Usage: python3 count_themes.py <path/to/review-coding.md>
Output: markdown tables, per source file and stratum.
"""
import re
import sys
from collections import defaultdict

ROW = re.compile(r"^\|\s*([^|#]+)#(R\d+)\s*\|(.*)\|\s*$")


def parse(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = ROW.match(line.strip())
            if not m:
                continue
            source, rid, rest = m.group(1).strip(), m.group(2), m.group(3)
            cells = [c.strip() for c in rest.split("|")]
            if len(cells) < 4:
                continue
            stratum, factor, sentiment, feature = cells[0], cells[1], cells[2], cells[3]
            rows.append((source, rid, stratum.lower(), factor.lower(), sentiment.lower(), feature))
    return rows


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    rows = parse(sys.argv[1])
    if not rows:
        print("No coded rows found. Check the table format.")
        sys.exit(1)

    groups = defaultdict(list)
    for r in rows:
        groups[(r[0], r[2])].append(r)

    for (source, stratum), items in sorted(groups.items()):
        reviews = {i[1] for i in items}
        n = len(reviews)
        print(f"\n## {source} | stratum: {stratum} | reviews coded: {n}\n")

        by_fs = defaultdict(set)
        by_feat = defaultdict(set)
        for _, rid, _, factor, sent, feat in items:
            if factor == "none":
                continue
            by_fs[(factor, sent)].add(rid)
            if feat and feat not in ("-", "—", "n/a"):
                by_feat[(factor, feat.lower(), sent)].add(rid)

        print("| Factor | Sentiment | Reviews | Share of sample |")
        print("|---|---|---|---|")
        for (factor, sent), ids in sorted(by_fs.items(), key=lambda x: (-len(x[1]), x[0])):
            print(f"| {factor} | {sent} | {len(ids)}/{n} | {len(ids) / n:.0%} |")

        if by_feat:
            print("\n| Factor | Specific feature or detail | Sentiment | Reviews |")
            print("|---|---|---|---|")
            for (factor, feat, sent), ids in sorted(by_feat.items(), key=lambda x: (-len(x[1]), x[0])):
                print(f"| {factor} | {feat} | {sent} | {len(ids)}/{n} |")

    print("\nNote: counts are distinct reviews. Counts for the `recent` stratum are the core sample; "
          "`low` and `high` are extra samples for depth and must not be mixed into core counts.")


if __name__ == "__main__":
    main()
