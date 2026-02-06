\# Mini Compiler (Python → RISC-V)



A simple compiler that translates arithmetic expressions into RISC-V assembly.



\## Example

Input:

a = b + c \* d



Output:

lw x1, b

lw x2, c

lw x3, d

mul x4, x2, x3

add x5, x1, x4

sw x5, a



\## Concepts

\- Lexical analysis

\- Parsing

\- Abstract Syntax Tree

\- Code generation



\## Tech

Python



