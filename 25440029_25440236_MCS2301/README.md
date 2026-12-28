# MiniLang (MCS2301 Group Assignment)

| Member | Index number |
|---|---|
| Ayesha Chandrasena | 25440029 |
| Udaya Herath | 25440236 |

YouTube video (unlisted): TODO: add the link before tagging `final`

Python 3.10 or later, standard library only. No build step.

## Variant

d1 = 9 (from 25440029) and d2 = 6 (from 25440236), as in `variant.txt`.

- `^` is left-associative, because d1 is odd: `2 ^ 3 ^ 2` = 64
- Construct A (d1 = 9): comparisons `<=` and `!=`
- Construct B (d2 = 6): modulo `%`

## Files

| File | Contents |
|---|---|
| `minilang.py` | Command-line entry point (starter kit) |
| `minilang_kit/lexer.py` | Lexer (starter kit) |
| `minilang_kit/ast_nodes.py` | AST node classes (starter kit) |
| `minilang_kit/errors.py` | Error classes (starter kit) |
| `minilang_kit/parser.py` | Recursive-descent parser (Task 2) |
| `minilang_kit/typechecker.py` | Type checker (Task 3) |
| `minilang_kit/interpreter.py` | Interpreter with static and dynamic scoping (Task 4) |
| `variant.txt` | d1 and d2 |
| `grammar.ebnf` | Grammar (Task 1) |
| `parse_tree.txt` | Parse trees of the three test sentences (Task 1) |
| `tests/` | Our test programs |
| `tests/public/` | The five public test programs |
| `run_tests.py` | Test runner (starter kit) |
| `results.txt` | Actual output of every test |

## Commands

Run everything from inside this directory:

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

## Running the tests

All tests, regenerating `results.txt`:

    python run_tests.py --cmd "python minilang.py"

The commands that apply to each test are listed below. The expected outputs
are in the `# expect` comments of each file.

`tests/01_power_left_assoc.ml`

    python minilang.py ast tests/01_power_left_assoc.ml
    python minilang.py check tests/01_power_left_assoc.ml
    python minilang.py run tests/01_power_left_assoc.ml --scope=static
    python minilang.py run tests/01_power_left_assoc.ml --scope=dynamic

`tests/02_construct_a.ml`

    python minilang.py ast tests/02_construct_a.ml
    python minilang.py check tests/02_construct_a.ml
    python minilang.py run tests/02_construct_a.ml --scope=static
    python minilang.py run tests/02_construct_a.ml --scope=dynamic

`tests/03_construct_b.ml`

    python minilang.py ast tests/03_construct_b.ml
    python minilang.py check tests/03_construct_b.ml
    python minilang.py run tests/03_construct_b.ml --scope=static
    python minilang.py run tests/03_construct_b.ml --scope=dynamic

`tests/04_negative_division.ml`

    python minilang.py ast tests/04_negative_division.ml
    python minilang.py check tests/04_negative_division.ml
    python minilang.py run tests/04_negative_division.ml --scope=static
    python minilang.py run tests/04_negative_division.ml --scope=dynamic

`tests/05_leap_years.ml`

    python minilang.py ast tests/05_leap_years.ml
    python minilang.py check tests/05_leap_years.ml
    python minilang.py run tests/05_leap_years.ml --scope=static
    python minilang.py run tests/05_leap_years.ml --scope=dynamic

`tests/06_not_equal_bools.ml`

    python minilang.py ast tests/06_not_equal_bools.ml
    python minilang.py check tests/06_not_equal_bools.ml
    python minilang.py run tests/06_not_equal_bools.ml --scope=static
    python minilang.py run tests/06_not_equal_bools.ml --scope=dynamic

`tests/07_scope_redefined.ml`

    python minilang.py ast tests/07_scope_redefined.ml
    python minilang.py check tests/07_scope_redefined.ml
    python minilang.py run tests/07_scope_redefined.ml --scope=static
    python minilang.py run tests/07_scope_redefined.ml --scope=dynamic

`tests/08_scope_parameter.ml`

    python minilang.py ast tests/08_scope_parameter.ml
    python minilang.py check tests/08_scope_parameter.ml
    python minilang.py run tests/08_scope_parameter.ml --scope=static
    python minilang.py run tests/08_scope_parameter.ml --scope=dynamic

`tests/09_type_error_out_of_scope.ml`

    python minilang.py ast tests/09_type_error_out_of_scope.ml
    python minilang.py check tests/09_type_error_out_of_scope.ml

`tests/10_type_error_bool_argument.ml`

    python minilang.py ast tests/10_type_error_bool_argument.ml
    python minilang.py check tests/10_type_error_bool_argument.ml

`tests/11_parse_error_chained_comparison.ml`

    python minilang.py ast tests/11_parse_error_chained_comparison.ml

`tests/12_parse_error_missing_else.ml`

    python minilang.py ast tests/12_parse_error_missing_else.ml

`tests/13_runtime_error_division.ml`

    python minilang.py ast tests/13_runtime_error_division.ml
    python minilang.py check tests/13_runtime_error_division.ml
    python minilang.py run tests/13_runtime_error_division.ml --scope=static
    python minilang.py run tests/13_runtime_error_division.ml --scope=dynamic

`tests/14_runtime_error_dynamic_only.ml`

    python minilang.py ast tests/14_runtime_error_dynamic_only.ml
    python minilang.py check tests/14_runtime_error_dynamic_only.ml
    python minilang.py run tests/14_runtime_error_dynamic_only.ml --scope=static
    python minilang.py run tests/14_runtime_error_dynamic_only.ml --scope=dynamic

`tests/public/01_arithmetic.ml`

    python minilang.py ast tests/public/01_arithmetic.ml
    python minilang.py check tests/public/01_arithmetic.ml
    python minilang.py run tests/public/01_arithmetic.ml --scope=static
    python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

`tests/public/02_let_if.ml`

    python minilang.py ast tests/public/02_let_if.ml
    python minilang.py check tests/public/02_let_if.ml
    python minilang.py run tests/public/02_let_if.ml --scope=static
    python minilang.py run tests/public/02_let_if.ml --scope=dynamic

`tests/public/03_scoping.ml`

    python minilang.py ast tests/public/03_scoping.ml
    python minilang.py check tests/public/03_scoping.ml
    python minilang.py run tests/public/03_scoping.ml --scope=static
    python minilang.py run tests/public/03_scoping.ml --scope=dynamic

`tests/public/04_type_error.ml`

    python minilang.py ast tests/public/04_type_error.ml
    python minilang.py check tests/public/04_type_error.ml

`tests/public/05_parse_error.ml`

    python minilang.py ast tests/public/05_parse_error.ml
