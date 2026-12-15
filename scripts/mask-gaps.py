#!/usr/bin/env python3
"""Replace leading and trailing gaps ('-') of each aligned sequence with 'N'.
Internal gaps are left untouched."""
import argparse
import re

LEADING = re.compile(r"^-+")
TRAILING = re.compile(r"-+$")


def mask(seq: str) -> str:
    seq = LEADING.sub(lambda m: "N" * len(m.group()), seq)
    seq = TRAILING.sub(lambda m: "N" * len(m.group()), seq)
    return seq


def read_fasta(path):
    name, chunks = None, []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith(">"):
                if name is not None:
                    yield name, "".join(chunks)
                name, chunks = line, []
            elif line:
                chunks.append(line.strip())
    if name is not None:
        yield name, "".join(chunks)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()

    n = 0
    with open(args.output, "w") as out:
        for header, seq in read_fasta(args.input):
            out.write(f"{header}\n{mask(seq)}\n")
            n += 1
    print(f"Processed {n} sequences")


if __name__ == "__main__":
    main()