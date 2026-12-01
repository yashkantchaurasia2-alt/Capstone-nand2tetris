# Capstone Project: Make the Computer Draw a Box

**Name:** _your name_
**Roll no.:** 2501410081
**Personal number K = 81**

| Derived value | Formula | Result |
|---|---|---|
| Extra assembler feature | K mod 3 = 81 mod 3 | **0** → save labels and variables in `symbols.txt` |
| Box start row | K | **row 81** |
| Box height | fixed | **20 rows** (rows 81–100) |
| Box width | 16 × ((K mod 4) + 1) = 16 × (1 + 1) | **32 pixels** (2 words per row) |

---

## Part A: Build the computer

- **CPU.hdl** decodes the instruction. Bit 15 tells an A-instruction from a C-instruction. The A register loads either the instruction (A-instruction) or the ALU output (C-instruction with d1). D loads when d2 is set. writeM = d3. The `a` bit chooses A or M as the ALU's y input. The jump bits j1/j2/j3 are ANDed with ng, zr and "positive", and if any of them match, the PC loads A. Otherwise it increments.
- **Memory.hdl** uses address bits 14 and 13 to pick RAM16K (0x0000–0x3FFF), Screen (0x4000–0x5FFF) or Keyboard (0x6000).
- **Computer.hdl** connects ROM32K, the CPU and Memory.

Built-in chips used: _list any, e.g. "none", or "ALU, because my lab ALU failed test X"_

**Test results:**

_Screenshot: CPU.tst, "End of script - Comparison ended successfully"_
_Screenshot: Memory.tst_
_Screenshot: ComputerAdd.tst_
_Screenshot: ComputerMax.tst_
_Screenshot: ComputerRect.tst_

---

## Part B: Assembler (`assembler.py`)

Run with: `python PartB_Assembler/assembler.py Prog.asm` (writes `Prog.hack` and `symbols.txt` next to the .asm file).

Folder layout: `PartA_Computer/` (HDL), `PartB_Assembler/` (assembler.py), `PartC_Box/` (Box.asm, Box.hack, symbols.txt).

1. **First reading:** each line has its `//` comment and all spaces removed, and empty lines are skipped. A line of the form `(LABEL)` stores LABEL with the ROM address of the next real instruction. Every other line is kept.
2. **Second reading:** `@number` becomes the number in 16-bit binary. `@symbol` is looked up in the table of predefined symbols (R0–R15, SP, LCL, ARG, THIS, THAT, SCREEN, KBD) plus the labels. If it isn't found, it is a new variable and gets the next free RAM address, starting from 16. A C-instruction `dest=comp;jump` becomes `111` + comp (7 bits, including `a`) + dest (3) + jump (3).
3. **Extra feature (K mod 3 = 0):** all labels (ROM addresses) and variables (RAM addresses) are written to `symbols.txt`.

**Test results:** the output for Add.asm, Max.asm, Rect.asm and Pong.asm matches the official assembler (checked with the Text Comparer / `diff`).

_Screenshot(s) of the comparison_

`symbols.txt` for Box.asm:

```
# Labels (ROM address)
LOOP	0
BLACK	8
DRAW	10
ROWLOOP	36

# Variables (RAM address)
color	16
addr	17
n	18
```

---

## Part C: Box program (`Box.asm`)

How it works:
1. Read `KBD`. If it is non-zero, set `color = -1` (all 16 bits black). Otherwise set `color = 0` (white).
2. Work out `addr = SCREEN + 32 × 81` (32 words per row). Multiplying by 32 is done by doubling five times.
3. Loop 20 times: write `color` into `addr` and `addr+1` (2 words = 32 pixels), then add 32 to `addr` to move to the next row.
4. Jump back to step 1. The box keeps being redrawn, so it disappears as soon as the key is released.

`Box.hack` (54 instructions) was produced with **my own assembler**, not the official one.

_Screenshot: CPU Emulator with a key held down, showing the black box at rows 81–100, 32 px wide_

---

## A mistake I fixed

_Write this in your own words about a real mistake you made. Example of the format:_
_"In Memory.hdl I first wrote the Mux4Way16 select as `sel=address[14..13]`, but the bits must be in the order `address[13..14]` (sel[0] = bit 13). Because of this, screen addresses were being read from RAM and Memory.tst failed at the screen rows. I found it by comparing the .out file with the .cmp file line by line."_
