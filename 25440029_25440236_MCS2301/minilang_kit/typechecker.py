"""Type checker for MiniLang (Task 3).

type_of follows the attribute grammar, with one case per AST node type:

    env             inherited attribute: maps each visible name to its type,
                    and is passed down the tree
    returned type   synthesised attribute: computed from the types of the
                    children, and passed up the tree
"""
from .ast_nodes import BinOp, Bool, Let, Node, Not, Num, Var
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
    # TODO: If, FunDef and Call.
    raise NotImplementedError(f"type checking of {type(node).__name__}")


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
