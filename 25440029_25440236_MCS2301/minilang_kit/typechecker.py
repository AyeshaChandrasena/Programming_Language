"""Type checker for MiniLang (Task 3).

Follows the attribute grammar in the report (Appendix A): the environment
`env` is the inherited attribute (variable/function name -> type) and the
returned type is the synthesised attribute. Raise TypeCheckError(message)
for type errors.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

ARITH_OPS = {"+", "-", "*", "/", "^", "%"}       # int x int -> int
INT_COMPARE_OPS = {"<", "==", "<="}              # int x int -> bool
BOOL_OPS = {"and", "or"}                         # bool x bool -> bool


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        return env[node.name]

    if isinstance(node, Not):
        t = type_of(node.expr, env)
        if t != BOOL:
            raise TypeCheckError(f"'not' expects a bool operand, got {t}")
        return BOOL

    if isinstance(node, BinOp):
        lt = type_of(node.left, env)
        rt = type_of(node.right, env)
        op = node.op
        if op in ARITH_OPS:
            if lt != INT or rt != INT:
                raise TypeCheckError(
                    f"'{op}' expects int operands, got {lt} and {rt}")
            return INT
        if op in INT_COMPARE_OPS:
            if lt != INT or rt != INT:
                raise TypeCheckError(
                    f"'{op}' expects int operands, got {lt} and {rt}")
            return BOOL
        if op == "!=":
            if lt != rt or lt not in (INT, BOOL):
                raise TypeCheckError(
                    f"'!=' expects two ints or two bools, got {lt} and {rt}")
            return BOOL
        if op in BOOL_OPS:
            if lt != BOOL or rt != BOOL:
                raise TypeCheckError(
                    f"'{op}' expects bool operands, got {lt} and {rt}")
            return BOOL
        raise TypeCheckError(f"unknown operator '{op}'")

    if isinstance(node, Let):
        t1 = type_of(node.value, env)
        return type_of(node.body, {**env, node.name: t1})

    if isinstance(node, If):
        ct = type_of(node.cond, env)
        if ct != BOOL:
            raise TypeCheckError(f"if condition must be bool, got {ct}")
        tt = type_of(node.then_branch, env)
        et = type_of(node.else_branch, env)
        if tt != et:
            raise TypeCheckError(
                f"if branches have different types: {tt} and {et}")
        return tt

    if isinstance(node, FunDef):
        # Not recursive: the function's own name is not visible in its body.
        body_env = {**env, node.param: INT}
        bt = type_of(node.body, body_env)
        if bt != INT:
            raise TypeCheckError(
                f"function '{node.name}' must return int, got {bt}")
        return type_of(node.rest, {**env, node.name: FUN})

    if isinstance(node, Call):
        if env.get(node.name) != FUN:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        at = type_of(node.arg, env)
        if at != INT:
            raise TypeCheckError(
                f"argument to '{node.name}' must be int, got {at}")
        return INT

    raise TypeCheckError(f"unsupported expression: {node}")


def check(node: Node) -> str:
    return type_of(node, {})
