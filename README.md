# SPCC Lab Programs (ESE-Focused)

This repository contains beginner-friendly SPCC practical programs aligned with smaller lab-version ESE tasks.

## Project Overview

The programs cover core compiler and system software experiments typically asked in SPCC lab practical exams:

1. Lexical analyzer (manual and Lex-style)
2. Left recursion removal
3. FIRST and FOLLOW
4. LL(1) parsing table and stack simulation
5. Intermediate code generation (infix conversion, quadruple, triple)
6. Basic block generation from TAC
7. Assembler records and symbol table
8. Macro processor tables
9. Linker/loader records and block table

## Prerequisites

1. Python 3.10+ (tested on Python 3.13)
2. Terminal (PowerShell / CMD)
3. Optional for Lex file: Flex + GCC (if running .l/.lex files)

## Python Version

- Recommended: Python 3.10 or higher
- Tested in this workspace: Python 3.13.6

## Dependencies

No external Python package is required to run the lab programs.

## How To Run (General)

1. Open terminal in project folder.
2. Run any program using:

```bash
python file_name.py
```

3. Enter input exactly as shown in sample input sections.

## Step-By-Step Execution (Exam Friendly)

1. Identify experiment name from question paper.
2. Open matching file from this repository.
3. Run with `python <file>.py`.
4. Enter grammar/expression/asm lines as asked.
5. Copy output into answer sheet if required.
6. Explain logic in viva using table/stack/symbol table shown by program.

---

## Main Programs

### assembler.py
Purpose:
Generate H record, E record, and Symbol Table (Symbol, Value) from simple assembly input.

How to Run:
`python assembler.py`

Example Command:
`python assembler.py`

Sample Input:
```
COPY START 1000
FIRST LDA ALPHA
ALPHA WORD 5
END
```

Expected Output:
```
H^COPY^001000^000006
E^001000
SYMBOL TABLE
Symbol  Value
FIRST   001000
ALPHA   001003
```

Command Line Arguments Needed:
No

Input File Needed:
No (interactive input)

### blocks.py
Purpose:
From TAC statements, find leaders and print all basic blocks.

How to Run:
`python blocks.py`

Example Command:
`python blocks.py`

Sample Input:
```
5
1: a=b+c
2: if a < b goto 5
3: t = a + b
4: goto 5
5: print t
```

Expected Output:
```
LEADERS: [1, 3, 5]
BASIC BLOCKS
Block 1 ...
Block 2 ...
Block 3 ...
Total Basic Blocks = 3
```

Command Line Arguments Needed:
No

Input File Needed:
No

### first.py
Purpose:
Compute FIRST set for each non-terminal.

How to Run:
`python first.py`

Example Command:
`python first.py`

Sample Input:
```
5
E->TR
R->+TR|#
T->FY
Y->*FY|#
F->(E)|i
```

Expected Output:
```
FIRST(E) = { (, i }
FIRST(R) = { #, + }
...
```

Command Line Arguments Needed:
No

Input File Needed:
No

### follow.py
Purpose:
Compute FOLLOW set for each non-terminal.

How to Run:
`python follow.py`

Example Command:
`python follow.py`

Sample Input:
```
5
E->TR
R->+TR|#
T->FY
Y->*FY|#
F->(E)|i
```

Expected Output:
```
FOLLOW(E) = { $, ) }
FOLLOW(T) = { $, ), + }
...
```

Command Line Arguments Needed:
No

Input File Needed:
No

### infixtopostfix.py
Purpose:
Convert infix expression to postfix and prefix.

How to Run:
`python infixtopostfix.py`

Example Command:
`python infixtopostfix.py`

Sample Input:
```
(a+b)*c
```

Expected Output:
```
Postfix: ab+c*
Prefix: *+abc
```

Command Line Arguments Needed:
No

Input File Needed:
No

### leftrecurr.py
Purpose:
Remove immediate left recursion for one production.

How to Run:
`python leftrecurr.py`

Example Command:
`python leftrecurr.py`

Sample Input:
```
E->E+T|T
```

Expected Output:
```
E -> T E'
E' -> +T E' | epsilon
```

Command Line Arguments Needed:
No

Input File Needed:
No

### lexx.py
Purpose:
Lexical analyzer in Python: identifies keywords, identifiers, numbers, operators, separators, strings.

How to Run:
`python lexx.py`

Example Command:
`python lexx.py`

Sample Input:
```
int count = 10;
```

Expected Output:
```
int     Keyword
count   Identifier
=       Operator
10      Number
;       Separator
```

Command Line Arguments Needed:
No

Input File Needed:
No

### ll1.py
Purpose:
Display LL(1) parsing table entries for standard expression grammar.

How to Run:
`python ll1.py`

Example Command:
`python ll1.py`

Sample Input:
No input required.

Expected Output:
```
M[E, i] = TR
M[R, +] = +TR
...
```

Command Line Arguments Needed:
No

Input File Needed:
No

### ll1stack.py
Purpose:
Simulate LL(1) parser stack and print Accepted/Rejected for input string.

How to Run:
`python ll1stack.py`

Example Command:
`python ll1stack.py`

Sample Input:
```
i+i*i$
```

Expected Output:
```
Stack  Input  Action
...
Accepted
```

Command Line Arguments Needed:
No

Input File Needed:
No

### macroprocessor.py
Purpose:
Generate DEFTAB and NAMTAB from macro definitions.

How to Run:
`python macroprocessor.py`

Example Command:
`python macroprocessor.py`

Sample Input:
```
MACRO
INCR &ARG
ADD &ARG,1
MEND
END
```

Expected Output:
```
DEFTAB
0 INCR &ARG
1 ADD &ARG,1
2 MEND

NAMTAB
Name  Start  End
INCR  0      2
```

Command Line Arguments Needed:
No

Input File Needed:
No

### quadruple.py
Purpose:
Generate quadruples from infix or postfix expression.

How to Run:
`python quadruple.py`

Example Command:
`python quadruple.py`

Sample Input:
```
infix
(a+b)*c
```

Expected Output:
```
POSTFIX USED: ab+c*
QUADRUPLES
Op  Arg1  Arg2  Res
+   a     b     t1
*   t1    c     t2
```

Command Line Arguments Needed:
No

Input File Needed:
No

### triple.py
Purpose:
Generate triples from infix or postfix expression.

How to Run:
`python triple.py`

Example Command:
`python triple.py`

Sample Input:
```
infix
(a+b)*c
```

Expected Output:
```
POSTFIX USED: ab+c*
TRIPLES
Index  Op  Arg1  Arg2
0      +   a     b
1      *   (0)   c
```

Command Line Arguments Needed:
No

Input File Needed:
No

### linkerloader.py
Purpose:
Generate BLOCK table, D record, R record, and local symbol table.

How to Run:
`python linkerloader.py`

Example Command:
`python linkerloader.py`

Sample Input:
```
PG1 START 0000
EXTDEF A, B
EXTREF C, D
ADD ABC
A SUB PQR
ADD ABC1
B MUL ABC
END
```

Expected Output:
```
BLOCK TABLE
...
D^A^000003^B^000009
R^C^D
LOCAL SYMBOL TABLE
A 000003
B 000009
```

Command Line Arguments Needed:
No

Input File Needed:
No

### RDrecord.py
Purpose:
Generate D record, R record, and local symbol table from EXTDEF/EXTREF style asm input.

How to Run:
`python RDrecord.py`

Example Command:
`python RDrecord.py`

Sample Input:
```
PG1 START 0000
EXTDEF A, B
EXTREF C, D
ADD ABC
A SUB PQR
ADD ABC1
B MUL ABC
END
```

Expected Output:
```
D^A^000003^B^000009
R^C^D
LOCAL SYMBOL TABLE
A 000003
B 000009
```

Command Line Arguments Needed:
No

Input File Needed:
No

### lexx.l.txt
Purpose:
Lex/Flex pattern-based lexical analyzer specification.

How to Run:
Use Flex in C environment.

Example Command:
```bash
flex lexx.l.txt
gcc lex.yy.c -o lexer
./lexer < test.c
```

Sample Input:
Any C-like source snippet.

Expected Output:
Reserved Word / Number / Identifier token categories.

Command Line Arguments Needed:
No

Input File Needed:
Yes (redirect source code file)

---

## Duplicate / Reference Folder

Folder: `recyclebin-main/`

These are additional/older variants for similar experiments:

1. assembler.py
2. block_table.py
3. codegen.py
4. firstfollow.py
5. imt.py
6. infix.py
7. leftrecur.py
8. lexer.lex
9. linker_record.py
10. ll1.py
11. lr1.py
12. macro.py

They are kept for practice/reference. Main execution-ready versions are in repository root.