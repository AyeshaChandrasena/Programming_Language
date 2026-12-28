"""Interpreter for MiniLang (Task 4).

evaluate(node, env, scope) follows the big-step rules  env |- e => v : it
returns the value v of the expression e in the environment env, which maps
each visible name to its value. The type checker has already accepted the
program, so operand types are not checked again here.

scope is 'static' or 'dynamic'; it only matters for function calls.
"""
from .ast_nodes import BinOp, Bool, If, Let, Node, Not, Num, Var


def evaluate(node: Node, env: dict, scope: str):
    match node:
        case Num(value) | Bool(value):
            return value
        case Var(name):
            return env[name]
        case Not(expr):
            return not evaluate(expr, env, scope)
        case BinOp("and", left, right):
            # Short-circuit: right is evaluated only if left is true.
            return evaluate(left, env, scope) and evaluate(right, env, scope)
        case BinOp("or", left, right):
            # Short-circuit: right is evaluated only if left is false.
            return evaluate(left, env, scope) or evaluate(right, env, scope)
        case BinOp(op, left, right):
            return apply_op(op, evaluate(left, env, scope),
                            evaluate(right, env, scope))
        case Let(name, value, body):
            # {**env, ...} makes a new environment and leaves env unchanged.
            bound = evaluate(value, env, scope)
            return evaluate(body, {**env, name: bound}, scope)
        case If(cond, then_branch, else_branch):
            # Only the chosen branch is evaluated.
            if evaluate(cond, env, scope):
                return evaluate(then_branch, env, scope)
            return evaluate(else_branch, env, scope)
    # TODO: FunDef and Call.
    raise NotImplementedError(f"evaluation of {type(node).__name__}")


def apply_op(op: str, a, b):
    """Apply a binary operator (other than and/or) to two values."""
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        # TODO: / and % must round toward zero (Python rounds down), and
        # division by zero and negative exponents must be run-time errors.
        case "/":
            return a // b
        case "%":
            return a % b
        case "^":
            return a ** b
        case "<":
            return a < b
        case "<=":
            return a <= b
        case "==":
            return a == b
        case "!=":
            return a != b
    raise ValueError(f"unknown operator: {op}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
