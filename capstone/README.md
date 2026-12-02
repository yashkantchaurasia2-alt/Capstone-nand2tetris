# Capstone: Make the Computer Draw a Box

Personal number **K = 81**

## Part A – Computer (`PartA_Computer/`)
`CPU.hdl`, `Memory.hdl` and `Computer.hdl` join the lab chips (gates, ALU, registers, RAM, PC) into the full Hack computer.
Tested with CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst.

## Part B – Assembler (`PartB_Assembler/`)
`assembler.py` turns Hack assembly (`.asm`) into machine code (`.hack`) in two passes:
1. Removes comments and blank lines, and records where each label is.
2. Turns every instruction into 16 bits. New variables get RAM addresses from 16 upward.

**Extra feature (K mod 3 = 0):** writes every label and variable with its address to `symbols.txt`.

    python PartB_Assembler/assembler.py Prog.asm

Tested on Add.asm, Max.asm, Rect.asm and Pong.asm against the official assembler.
The test programs and the official output (`.cmp`) are in `PartB_Assembler/tests/`. Run all four tests with:

    python PartB_Assembler/compare.py

## Part C – Box program (`PartC_Box/`)
`Box.asm` shows a black box while any key is pressed and clears it when the key is released.
- Start row: 81 (K)
- Height: 20 rows (rows 81–100)
- Width: 16 × ((81 mod 4) + 1) = 32 pixels

`Box.hack` was made with the assembler from Part B.
