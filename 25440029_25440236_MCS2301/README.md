# MiniLang (MCS2301 Group Assignment)

| Member | Index number |
|---|---|
| Ayesha Chandrasena | 25440029 |
| Udaya Herath | 25440236 |

Python 3.10 or later, standard library only. No build step.

## Variant

d1 = 9 (from 25440029) and d2 = 6 (from 25440236), as in `variant.txt`.

- `^` is left-associative, because d1 is odd: `2 ^ 3 ^ 2` = 64
- Construct A (d1 = 9): comparisons `<=` and `!=`
- Construct B (d2 = 6): modulo `%`

## Status

The lexer, AST classes and test runner come from the starter kit.
The grammar (`grammar.ebnf`), parse trees (`parse_tree.txt`), parser, type
checker and interpreter are complete. Our own test programs are still to come.

## Commands

Run from inside this directory:

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic
    python run_tests.py

YouTube video: to be added before submission.
