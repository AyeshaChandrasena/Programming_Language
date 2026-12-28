"""Interpreter for MiniLang (Task 4).

evaluate(node, env, scope) follows the big-step rules  env |- e => v : it
returns the value v of the expression e in the environment env, which maps
each visible name to its value. The type checker has already accepted the
program, so operand types are not checked again here.

scope is 'static' or 'dynamic'; it only matters for function calls.
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var


@dataclass
class Closure:
    """A function value: its parameter, its body, and the environment in
    which it was defined (used only under static scoping)."""
    param: str
    body: Node
    env: dict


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
        case FunDef(name, param, body, rest):
            # The body is not evaluated until the function is called.
            closure = Closure(param, body, env)
            return evaluate(rest, {**env, name: closure}, scope)
        case Call(name, arg):
            closure = env[name]
            arg_value = evaluate(arg, env, scope)
            # The only difference between the scoping modes: free variables
            # of the body are looked up where the function was defined
            # (static) or where it is called (dynamic).
            base = closure.env if scope == "static" else env
            return evaluate(closure.body, {**base, closure.param: arg_value}, scope)
    raise TypeError(f"unknown AST node: {type(node).__name__}")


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
