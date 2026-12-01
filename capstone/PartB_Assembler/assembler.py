"""
assembler.py - Hack assembler (Capstone Part B)

Usage:   python assembler.py Prog.asm
Output:  Prog.hack     (16-bit binary, one instruction per line)
         symbols.txt   (extra feature for K mod 3 = 0: every label and
                        variable with its address)

Two readings:
  1st reading - strip comments / blank lines, record (LABEL) -> ROM address
  2nd reading - translate every line to 16 bits; new variables get RAM 16, 17, ...
"""

import os
import sys

# ---------------- tables ----------------

COMP = {
    # a = 0
    "0":   "0101010", "1":   "0111111", "-1":  "0111010",
    "D":   "0001100", "A":   "0110000", "!D":  "0001101",
    "!A":  "0110001", "-D":  "0001111", "-A":  "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    # a = 1  (A replaced by M)
    "M":   "1110000", "!M":  "1110001", "-M":  "1110011",
    "M+1": "1110111", "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111", "D&M": "1000000",
    "D|M": "1010101",
}

DEST = {
    "":    "000", "M":   "001", "D":   "010", "MD":  "011",
    "A":   "100", "AM":  "101", "AD":  "110", "AMD": "111",
}

JUMP = {
    "":    "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED["R" + str(i)] = i


# ---------------- helpers ----------------

def clean(line):
    """Remove // comments and all whitespace."""
    line = line.split("//")[0]
    return "".join(line.split())


def c_instruction(text):
    """Translate dest=comp;jump into 16 bits."""
    dest, comp, jump = "", text, ""
    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    # accept M=D or MD/DM in any order (e.g. "DM")
    dest_key = "".join(sorted(dest, key="AMD".index)) if set(dest) <= set("AMD") else dest
    return "111" + COMP[comp] + DEST[dest_key] + JUMP[jump]


# ---------------- assembler ----------------

def assemble(lines):
    """Return (list of 16-bit strings, labels dict, variables dict)."""
    symbols = dict(PREDEFINED)
    labels = {}

    # ---- first reading: labels ----
    code = []
    for line in lines:
        text = clean(line)
        if not text:
            continue
        if text.startswith("(") and text.endswith(")"):
            name = text[1:-1]
            labels[name] = len(code)     # address of the NEXT instruction
            symbols[name] = len(code)
        else:
            code.append(text)

    # ---- second reading: translate ----
    variables = {}
    next_var = 16
    out = []
    for text in code:
        if text.startswith("@"):
            value = text[1:]
            if value.isdigit():
                address = int(value)
            else:
                if value not in symbols:
                    symbols[value] = next_var
                    variables[value] = next_var
                    next_var += 1
                address = symbols[value]
            out.append(format(address, "016b"))
        else:
            out.append(c_instruction(text))
    return out, labels, variables


def write_symbols(path, labels, variables):
    with open(path, "w") as f:
        f.write("# Labels (ROM address)\n")
        for name, addr in labels.items():
            f.write(f"{name}\t{addr}\n")
        f.write("\n# Variables (RAM address)\n")
        for name, addr in variables.items():
            f.write(f"{name}\t{addr}\n")


def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py Prog.asm")
        sys.exit(1)

    asm_path = sys.argv[1]
    with open(asm_path) as f:
        lines = f.readlines()

    binary, labels, variables = assemble(lines)

    hack_path = os.path.splitext(asm_path)[0] + ".hack"
    with open(hack_path, "w") as f:
        f.write("\n".join(binary) + "\n")

    sym_path = os.path.join(os.path.dirname(os.path.abspath(asm_path)), "symbols.txt")
    write_symbols(sym_path, labels, variables)

    print(f"Wrote {hack_path} ({len(binary)} instructions)")
    print(f"Wrote {sym_path} ({len(labels)} labels, {len(variables)} variables)")


if __name__ == "__main__":
    main()
