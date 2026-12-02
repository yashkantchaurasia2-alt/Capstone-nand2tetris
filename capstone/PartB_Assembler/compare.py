"""
compare.py - test the assembler on Add, Max, Rect and Pong.

Usage:  python compare.py
For each tests/Prog.asm it runs assembler.py, then compares the new
tests/Prog.hack line by line with tests/Prog.cmp (official assembler output).
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.join(HERE, "tests")
ASSEMBLER = os.path.join(HERE, "assembler.py")


def read_lines(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


all_ok = True
for name in ["Add", "Max", "Rect", "Pong"]:
    asm = os.path.join(TESTS, name + ".asm")
    subprocess.run([sys.executable, ASSEMBLER, asm], check=True, capture_output=True)

    mine = read_lines(os.path.join(TESTS, name + ".hack"))
    official = read_lines(os.path.join(TESTS, name + ".cmp"))

    diffs = [i + 1 for i, (a, b) in enumerate(zip(mine, official)) if a != b]
    ok = len(mine) == len(official) and not diffs
    all_ok = all_ok and ok

    status = "MATCH" if ok else "MISMATCH"
    print(f"{name:5} {len(mine):6} lines, {len(diffs)} differences -> {status}")
    if diffs:
        print("   first different line:", diffs[0])

print("\nAll tests passed." if all_ok else "\nSome tests failed.")
