// Box.asm - Capstone Part C
// K = 81 (roll no. 2501410081)
// Box: starts at row K = 81, 20 rows tall,
//      width = 16 * ((K mod 4) + 1) = 16 * 2 = 32 pixels (2 words), from the left edge.
// While any key is pressed the box is black; when released it is white again.

(LOOP)
    // ---- key check: color = -1 (black) if key pressed, else 0 (white) ----
    @KBD
    D=M
    @BLACK
    D;JNE
    @color
    M=0
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1

(DRAW)
    // ---- addr = SCREEN + 32 * row ----
    @81            // starting row = K  (change this to move the box up/down)
    D=A
    @addr
    M=D            // addr = row
    D=M
    D=D+M          // row*2
    @addr
    M=D
    D=D+M          // row*4
    @addr
    M=D
    D=D+M          // row*8
    @addr
    M=D
    D=D+M          // row*16
    @addr
    M=D
    D=D+M          // row*32
    @SCREEN
    D=D+A
    @addr
    M=D            // addr = SCREEN + 32*row

    // ---- n = number of rows ----
    @20
    D=A
    @n
    M=D

(ROWLOOP)
    @color
    D=M
    @addr
    A=M
    M=D            // word 1 of this row (pixels 0-15)
    @addr
    A=M+1
    M=D            // word 2 of this row (pixels 16-31)

    @32
    D=A
    @addr
    M=D+M          // next row

    @n
    MD=M-1
    @ROWLOOP
    D;JGT

    @LOOP
    0;JMP
