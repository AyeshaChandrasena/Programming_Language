"""Interpreter for MiniLang (Task 4).

evaluate(node, env, scope) follows the big-step rules  env |- e => v : it
returns the value v of the expression e in the environment env, which maps
each visible name to its value.

scope is 'static' or 'dynamic'; it only matters for function calls.

The type checker assumes static scoping. Under dynamic scoping a name used in
a function body can refer to a different binding at the call, with a different
type, so values are checked again here and a mismatch is a run-time error.
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import RuntimeErrorML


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
            if isinstance(env[name], Closure):
                raise RuntimeErrorML(f"function '{name}' used as a variable")
            return env[name]
        case Not(expr):
            return not need_bool(evaluate(expr, env, scope), "'not'")
        case BinOp("and", left, right):
            # Short-circuit: right is evaluated only if left is true.
            return (need_bool(evaluate(left, env, scope), "'and'")
                    and need_bool(evaluate(right, env, scope), "'and'"))
        case BinOp("or", left, right):
            # Short-circuit: right is evaluated only if left is false.
            return (need_bool(evaluate(left, env, scope), "'or'")
                    or need_bool(evaluate(right, env, scope), "'or'"))
        case BinOp(op, left, right):
            return apply_op(op, evaluate(left, env, scope),
                            evaluate(right, env, scope))
        case Let(name, value, body):
            # {**env, ...} makes a new environment and leaves env unchanged.
            bound = evaluate(value, env, scope)
            return evaluate(body, {**env, name: bound}, scope)
        case If(cond, then_branch, else_branch):
            # Only the chosen branch is evaluated.
            if need_bool(evaluate(cond, env, scope), "if condition"):
                return evaluate(then_branch, env, scope)
            return evaluate(else_branch, env, scope)
        case FunDef(name, param, body, rest):
            # The body is not evaluated until the function is called.
            closure = Closure(param, body, env)
            return evaluate(rest, {**env, name: closure}, scope)
        case Call(name, arg):
            closure = env[name]
            if not isinstance(closure, Closure):
                raise RuntimeErrorML(f"'{name}' is not a function at this call")
            arg_value = need_int(evaluate(arg, env, scope), f"argument of '{name}'")
            # The only difference between the scoping modes: free variables
            # of the body are looked up where the function was defined
            # (static) or where it is called (dynamic).
            base = closure.env if scope == "static" else env
            call_env = {**base, closure.param: arg_value}
            try:
                result = evaluate(closure.body, call_env, scope)
            except RecursionError:
                # Possible only under dynamic scoping, where a body can find
                # its own function's name in the environment at the call.
                raise RuntimeErrorML(f"too many nested calls of '{name}'") from None
            return need_int(result, f"result of '{name}'")
    raise TypeError(f"unknown AST node: {type(node).__name__}")


def need_int(value, where: str) -> int:
    # bool is a subclass of int in Python, so it must be excluded explicitly.
    if isinstance(value, bool):
        raise RuntimeErrorML(f"{where} needs int, got bool")
    return value


def need_bool(value, where: str) -> bool:
    if not isinstance(value, bool):
        raise RuntimeErrorML(f"{where} needs bool, got int")
    return value


def divide(a: int, b: int) -> int:
    """Integer division rounding toward zero (Python's // rounds down)."""
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def apply_op(op: str, a, b):
    """Apply a binary operator (other than and/or) to two values."""
    if op == "!=":
        if isinstance(a, bool) != isinstance(b, bool):
            raise RuntimeErrorML("'!=' needs two ints or two bools")
        return a != b
    need_int(a, f"'{op}'")
    need_int(b, f"'{op}'")
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            if b == 0:
                raise RuntimeErrorML("division by zero")
            return divide(a, b)
        case "%":
            if b == 0:
                raise RuntimeErrorML("modulo by zero")
            return a - b * divide(a, b)     # remainder has the sign of a
        case "^":
            if b < 0:
                raise RuntimeErrorML("negative exponent")
            return a ** b
        case "<":
            return a < b
        case "<=":
            return a <= b
        case "==":
            return a == b
    raise ValueError(f"unknown operator: {op}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
