# MiniLang (MCS2301 Group Assignment)

| Member | Index number |
|---|---|
| Ayesha Chandrasena | 25440029 |
| Udaya Herath | 25440236 |

Variant: d1 = 9, d2 = 6 (see `variant.txt`). `^` is left-associative; the two
extra constructs are comparisons `<=`/`!=` (construct A) and modulo `%`
(construct B).

YouTube video (unlisted): TODO - add link before submission

Language: Python 3.10 or later, standard library only. No build step.

## Layout

| File / folder | Contents |
|---|---|
| `minilang.py` | Command-line entry point (`run`, `ast`, `check`) |
| `minilang_kit/lexer.py` | Lexer |
| `minilang_kit/ast_nodes.py` | AST node classes; `sexp()` prints the required S-expression |
| `minilang_kit/parser.py` | Recursive-descent parser (Task 2) |
| `minilang_kit/typechecker.py` | Type checker (Task 3) |
| `minilang_kit/interpreter.py` | Interpreter with static/dynamic scoping (Task 4) |
| `minilang_kit/errors.py` | `ParseError`, `TypeCheckError`, `RuntimeErrorML` |
| `grammar.ebnf` | Task 1 grammar |
| `parse_tree.txt` | Task 1 parse trees (three, one per line) |
| `variant.txt` | Our digits d1 and d2, one per line |
| `tests/` | Our 12 test programs |
| `tests/public/` | The 5 public test programs |
| `run_tests.py` | Test runner; writes `results.txt` |
| `results.txt` | Actual output of every test (as in report Appendix C) |

## Commands

Run from inside this directory (`25440029_25440236_MCS2301/`):

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

For example:

    python minilang.py run tests/05_scope_shadow.ml --scope=static
    python minilang.py run tests/05_scope_shadow.ml --scope=dynamic

## Running the tests

    python run_tests.py                 # every .ml file under tests/
    python run_tests.py tests/public     # just the public tests

This prints PASS/FAIL for every `# expect` line and regenerates `results.txt`.
