"""Recursive-descent parser for MiniLang (Task 2).

There is one parse_... method per nonterminal of grammar.ebnf. Recursive
descent cannot handle left recursion, because the method would call itself
forever without consuming a token. Left-recursive rules are therefore
rewritten as loops:

    X ::= X op Y | Y      becomes      X ::= Y { op Y }

Each time round the loop, the tree built so far becomes the left operand,
which keeps the operator left-associative.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import ParseError
from .lexer import Token, tokenize

COMP_OPS = ("<", "==", "<=", "!=")    # <= and != are variant construct A (d1 = 9)
ADD_OPS = ("+", "-")
MUL_OPS = ("*", "/", "%")    # % is variant construct B (d2 = 6)


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def check_op(self, ops: tuple[str, ...]) -> bool:
        """Return whether the next token is one of the given operators."""
        tok = self.peek()
        return tok.kind == "OP" and tok.value in ops

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        # Expr ::= LetExpr | FunExpr | IfExpr | OrExpr
        if self.match("KEYWORD", "let"):
            # LetExpr and FunExpr both start with "let"; the next token decides.
            if self.match("KEYWORD", "fun"):
                return self.parse_fun()
            return self.parse_let()
        if self.match("KEYWORD", "if"):
            return self.parse_if()
        return self.parse_or()

    def parse_let(self) -> Node:
        # LetExpr ::= "let" IDENT "=" Expr "in" Expr   ("let" already read)
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        body = self.parse_expr()
        return Let(name, value, body)

    def parse_fun(self) -> Node:
        # FunExpr ::= "let" "fun" IDENT "(" IDENT ")" "=" Expr "in" Expr
        # ("let" "fun" already read)
        name = self.expect("IDENT").value
        self.expect("OP", "(")
        param = self.expect("IDENT").value
        self.expect("OP", ")")
        self.expect("OP", "=")
        body = self.parse_expr()
        self.expect("KEYWORD", "in")
        rest = self.parse_expr()
        return FunDef(name, param, body, rest)

    def parse_if(self) -> Node:
        # IfExpr ::= "if" Expr "then" Expr "else" Expr   ("if" already read)
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()
        return If(cond, then_branch, else_branch)

    def parse_or(self) -> Node:
        # OrExpr ::= AndExpr { "or" AndExpr }
        left = self.parse_and()
        while self.match("KEYWORD", "or"):
            left = BinOp("or", left, self.parse_and())
        return left

    def parse_and(self) -> Node:
        # AndExpr ::= NotExpr { "and" NotExpr }
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            left = BinOp("and", left, self.parse_not())
        return left

    def parse_not(self) -> Node:
        # NotExpr ::= "not" NotExpr | CompExpr
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comp()

    def parse_comp(self) -> Node:
        # CompExpr ::= AddExpr [ CompOp AddExpr ]
        # "if", not "while": comparisons are non-associative, so a second
        # comparison operator is left unread and becomes a parse error.
        left = self.parse_add()
        if self.check_op(COMP_OPS):
            op = self.advance().value
            return BinOp(op, left, self.parse_add())
        return left

    def parse_add(self) -> Node:
        # AddExpr ::= MulExpr { AddOp MulExpr }
        left = self.parse_mul()
        while self.check_op(ADD_OPS):
            op = self.advance().value
            left = BinOp(op, left, self.parse_mul())
        return left

    def parse_mul(self) -> Node:
        # MulExpr ::= PowExpr { MulOp PowExpr }
        left = self.parse_pow()
        while self.check_op(MUL_OPS):
            op = self.advance().value
            left = BinOp(op, left, self.parse_pow())
        return left

    def parse_pow(self) -> Node:
        # PowExpr ::= Atom { "^" Atom }   (left-associative: d1 = 9 is odd)
        left = self.parse_atom()
        while self.match("OP", "^"):
            left = BinOp("^", left, self.parse_atom())
        return left

    def parse_atom(self) -> Node:
        # Atom ::= INT | "true" | "false" | IDENT | IDENT "(" Expr ")"
        #        | "(" Expr ")"
        tok = self.peek()
        if self.match("INT"):
            return Num(int(tok.value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.match("IDENT"):
            if self.match("OP", "("):       # a call, not a variable
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(tok.value, arg)
            return Var(tok.value)
        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node
        raise ParseError(tok.line, tok.col, "expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
