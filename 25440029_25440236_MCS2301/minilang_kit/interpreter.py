"""Interpreter for MiniLang (Task 4).

scope is 'static' or 'dynamic'. Raises RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so trunc_div/trunc_mod below are used instead of
Python's // and % directly.
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import RuntimeErrorML


@dataclass
class Closure:
    """A function value. `env` is the environment captured at the
    `let fun` definition; it is only used under static scoping. Under
    dynamic scoping the call uses the caller's environment instead."""
    param: str
    body: Node
    env: dict


def trunc_div(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return -q if (a < 0) != (b < 0) else q


def trunc_mod(a: int, b: int) -> int:
    return a - trunc_div(a, b) * b


def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, Num):
        return node.value
    if isinstance(node, Bool):
        return node.value
    if isinstance(node, Var):
        return env[node.name]

    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)

    if isinstance(node, BinOp):
        op = node.op
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)
        if op == "+":
            return left + right
        if op == "-":
            return left - right
        if op == "*":
            return left * right
        if op == "/":
            if right == 0:
                raise RuntimeErrorML("division by zero")
            return trunc_div(left, right)
        if op == "%":
            if right == 0:
                raise RuntimeErrorML("modulo by zero")
            return trunc_mod(left, right)
        if op == "^":
            if right < 0:
                raise RuntimeErrorML("negative exponent")
            return left ** right
        if op == "<":
            return left < right
        if op == "<=":
            return left <= right
        if op == "==":
            return left == right
        if op == "!=":
            return left != right
        if op == "and":
            return left and right
        if op == "or":
            return left or right
        raise RuntimeErrorML(f"unknown operator '{op}'")

    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: value}, scope)

    if isinstance(node, If):
        if evaluate(node.cond, env, scope):
            return evaluate(node.then_branch, env, scope)
        return evaluate(node.else_branch, env, scope)

    if isinstance(node, FunDef):
        # Not recursive: the closure's captured env does not include its
        # own name.
        closure = Closure(node.param, node.body, env)
        return evaluate(node.rest, {**env, node.name: closure}, scope)

    if isinstance(node, Call):
        closure: Closure = env[node.name]
        arg_value = evaluate(node.arg, env, scope)
        if scope == "static":
            call_env = {**closure.env, closure.param: arg_value}
        else:
            call_env = {**env, closure.param: arg_value}
        return evaluate(closure.body, call_env, scope)

    raise RuntimeErrorML(f"unsupported expression: {node}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
