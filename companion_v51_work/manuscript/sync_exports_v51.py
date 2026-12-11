#!/usr/bin/env python3
"""Regenerate/check the v51 standalone TeX and body-only text exports.

From the repository root:

    python3 companion_v51_work/manuscript/sync_exports_v51.py
    python3 companion_v51_work/manuscript/sync_exports_v51.py --check

The script never edits the main TeX source or any PDF.
"""
from pathlib import Path
import argparse
import re
import sys

HERE = Path(__file__).resolve().parent
MAIN = HERE / "companion_categorical_v51.tex"
STANDALONE = HERE / "companion_categorical_v51_standalone.tex"
MAIN_TEXT = HERE / "companion_categorical_v51.txt"
STANDALONE_TEXT = HERE / "companion_categorical_v51_standalone.txt"
INPUT_PATTERN = re.compile(r"(?m)^\\input\{([^}]+)\}\s*$")


def expanded_standalone(main_source):
    def inline(match):
        name = match.group(1)
        path = HERE / f"{name}.tex"
        if not path.is_file():
            raise FileNotFoundError(f"missing main-source input: {path}")
        body = path.read_text(encoding="utf-8").rstrip("\n")
        return (f"% ----- begin {name}.tex -----\n"
                f"{body}\n"
                f"% ----- end {name}.tex -----")

    return INPUT_PATTERN.sub(inline, main_source)


def body_export(source, label):
    lines = source.splitlines(keepends=True)
    intro = next((i for i, line in enumerate(lines)
                  if line.startswith(r"\section{Introduction}")), None)
    if intro is None:
        raise ValueError(f"{label}: missing introduction section")
    start = (intro - 1 if intro and
             lines[intro - 1].lstrip().startswith("% ===") else intro)
    declarations = next((i for i in range(intro, len(lines))
                         if lines[i].startswith(r"\section*{Declarations}")), None)
    if declarations is None:
        raise ValueError(f"{label}: missing declarations boundary")
    return "".join(lines[start:declarations]).rstrip() + "\n\n\\end{document}\n"


def outputs():
    main_source = MAIN.read_text(encoding="utf-8")
    standalone_source = expanded_standalone(main_source)
    return {
        STANDALONE: standalone_source,
        MAIN_TEXT: body_export(main_source, "main source"),
        STANDALONE_TEXT: body_export(standalone_source, "standalone source"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="fail instead of writing if an export is stale")
    args = parser.parse_args()
    expected = outputs()
    stale = []
    for path, content in expected.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(path.name)
            else:
                print(f"PASS {path.name} is synchronized")
        else:
            path.write_text(content, encoding="utf-8")
            print(f"WROTE {path.name}")
    if stale:
        print("STALE exports: " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
