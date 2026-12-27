"""Type checker for MiniLang (Task 3).

type_of follows the attribute grammar, with one case per AST node type:

    env             inherited attribute: maps each visible name to its type,
                    and is passed down the tree
    returned type   synthesised attribute: computed from the types of the
                    children, and passed up the tree
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

# Operators whose operand types are fixed: op -> (operand type, result type).
# != is not here because it accepts two ints or two bools.
OPERATOR_TYPES = {
    "+": (INT, INT), "-": (INT, INT), "*": (INT, INT), "/": (INT, INT),
    "^": (INT, INT), "%": (INT, INT),
    "<": (INT, BOOL), "==": (INT, BOOL), "<=": (INT, BOOL),
    "and": (BOOL, BOOL), "or": (BOOL, BOOL),
}


def type_of(node: Node, env: dict[str, str]) -> str:
    match node:
        case Num():
            return INT
        case Bool():
            return BOOL
        case Var(name):
            if name not in env:
                raise TypeCheckError(f"undeclared variable '{name}'")
            if env[name] == FUN:
                # Functions can only be called; they are not values.
                raise TypeCheckError(f"function '{name}' used as a variable")
            return env[name]
        case Not(expr):
            t = type_of(expr, env)
            if t != BOOL:
                raise TypeCheckError(f"'not' needs a bool operand, got {t}")
            return BOOL
        case BinOp(op, left, right):
            return type_of_binop(op, type_of(left, env), type_of(right, env))
        case Let(name, value, body):
            # The value is checked in env, so name is visible only in body.
            # {**env, ...} makes a new environment and leaves env unchanged.
            value_type = type_of(value, env)
            return type_of(body, {**env, name: value_type})
        case If(cond, then_branch, else_branch):
            cond_type = type_of(cond, env)
            if cond_type != BOOL:
                raise TypeCheckError(f"if condition must be bool, got {cond_type}")
            then_type = type_of(then_branch, env)
            else_type = type_of(else_branch, env)
            if then_type != else_type:
                raise TypeCheckError("if branches have different types: "
                                     f"{then_type} and {else_type}")
            return then_type
        case FunDef(name, param, body, rest):
            # The body sees the parameter but not the function's own name,
            # because functions are not recursive.
            body_type = type_of(body, {**env, param: INT})
            if body_type != INT:
                raise TypeCheckError(
                    f"function '{name}' must return int, got {body_type}")
            return type_of(rest, {**env, name: FUN})
        case Call(name, arg):
            if name not in env:
                raise TypeCheckError(f"undeclared function '{name}'")
            if env[name] != FUN:
                raise TypeCheckError(f"'{name}' is not a function, it is {env[name]}")
            arg_type = type_of(arg, env)
            if arg_type != INT:
                raise TypeCheckError(
                    f"argument of '{name}' must be int, got {arg_type}")
            return INT
    raise TypeError(f"unknown AST node: {type(node).__name__}")


def type_of_binop(op: str, left: str, right: str) -> str:
    """Return the result type of `left op right`, given the operand types."""
    if op == "!=":
        if left != right or left not in (INT, BOOL):
            raise TypeCheckError(
                f"'!=' needs two ints or two bools, got {left} and {right}")
        return BOOL
    operand, result = OPERATOR_TYPES[op]
    if left != operand or right != operand:
        raise TypeCheckError(
            f"'{op}' needs {operand} operands, got {left} and {right}")
    return result


def check(node: Node) -> str:
    return type_of(node, {})
