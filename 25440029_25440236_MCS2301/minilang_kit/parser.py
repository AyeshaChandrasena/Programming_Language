"""Recursive-descent parser for MiniLang (Task 2).

The helper methods below handle the token stream and produce parse errors
in the required format. There is one parse_... method per nonterminal of
grammar.ebnf; left-recursive rules are rewritten as loops (left-associative
levels: or, and, +, -, *, /, %, ^) or as a single optional comparison
(non-associative) or right recursion (not).
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Node, Not, Num, Var
from .errors import ParseError
from .lexer import Token, tokenize

COMPARISON_OPS = {"<", "==", "<=", "!="}
ADD_OPS = {"+", "-"}
MUL_OPS = {"*", "/", "%"}


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def peek_next(self) -> Token:
        idx = self.pos + 1
        return self.tokens[idx] if idx < len(self.tokens) else self.tokens[-1]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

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
        # Expr ::= LetExpr | FunExpr | IfExpr | OrExpr ;
        if self.check("KEYWORD", "let"):
            if self.peek_next().kind == "KEYWORD" and self.peek_next().value == "fun":
                return self.parse_fun_expr()
            return self.parse_let_expr()
        if self.check("KEYWORD", "if"):
            return self.parse_if_expr()
        return self.parse_or_expr()

    def parse_let_expr(self) -> Node:
        # LetExpr ::= "let" IDENT "=" Expr "in" Expr ;
        self.expect("KEYWORD", "let")
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        body = self.parse_expr()
        return Let(name, value, body)

    def parse_fun_expr(self) -> Node:
        # FunExpr ::= "let" "fun" IDENT "(" IDENT ")" "=" Expr "in" Expr ;
        self.expect("KEYWORD", "let")
        self.expect("KEYWORD", "fun")
        name = self.expect("IDENT").value
        self.expect("OP", "(")
        param = self.expect("IDENT").value
        self.expect("OP", ")")
        self.expect("OP", "=")
        body = self.parse_expr()
        self.expect("KEYWORD", "in")
        rest = self.parse_expr()
        return FunDef(name, param, body, rest)

    def parse_if_expr(self) -> Node:
        # IfExpr ::= "if" Expr "then" Expr "else" Expr ;
        self.expect("KEYWORD", "if")
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()
        return If(cond, then_branch, else_branch)

    def parse_or_expr(self) -> Node:
        # OrExpr ::= AndExpr { "or" AndExpr } ;  (left-associative)
        left = self.parse_and_expr()
        while self.match("KEYWORD", "or"):
            right = self.parse_and_expr()
            left = BinOp("or", left, right)
        return left

    def parse_and_expr(self) -> Node:
        # AndExpr ::= NotExpr { "and" NotExpr } ;  (left-associative)
        left = self.parse_not_expr()
        while self.match("KEYWORD", "and"):
            right = self.parse_not_expr()
            left = BinOp("and", left, right)
        return left

    def parse_not_expr(self) -> Node:
        # NotExpr ::= "not" NotExpr | CompExpr ;
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not_expr())
        return self.parse_comp_expr()

    def parse_comp_expr(self) -> Node:
        # CompExpr ::= AddExpr [ CompOp AddExpr ] ;  (non-associative: at
        # most one comparison, so a second one left in the stream is a
        # syntax error, caught by the caller expecting EOF/keyword/operator.)
        left = self.parse_add_expr()
        if self.check("OP") and self.peek().value in COMPARISON_OPS:
            op = self.advance().value
            right = self.parse_add_expr()
            return BinOp(op, left, right)
        return left

    def parse_add_expr(self) -> Node:
        # AddExpr ::= MulExpr { ("+" | "-") MulExpr } ;  (left-associative)
        left = self.parse_mul_expr()
        while self.check("OP") and self.peek().value in ADD_OPS:
            op = self.advance().value
            right = self.parse_mul_expr()
            left = BinOp(op, left, right)
        return left

    def parse_mul_expr(self) -> Node:
        # MulExpr ::= PowExpr { ("*" | "/" | "%") PowExpr } ;  (left-assoc.)
        left = self.parse_pow_expr()
        while self.check("OP") and self.peek().value in MUL_OPS:
            op = self.advance().value
            right = self.parse_pow_expr()
            left = BinOp(op, left, right)
        return left

    def parse_pow_expr(self) -> Node:
        # PowExpr ::= Atom { "^" Atom } ;
        # Variant: d1 = 9 is odd, so ^ is left-associative (a loop, not
        # right recursion).
        left = self.parse_atom()
        while self.match("OP", "^"):
            right = self.parse_atom()
            left = BinOp("^", left, right)
        return left

    def parse_atom(self) -> Node:
        # Atom ::= INT | "true" | "false" | IDENT "(" Expr ")" | IDENT
        #        | "(" Expr ")" ;
        if self.check("INT"):
            return Num(int(self.advance().value))
        if self.check("KEYWORD", "true"):
            self.advance()
            return Bool(True)
        if self.check("KEYWORD", "false"):
            self.advance()
            return Bool(False)
        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
        if self.match("OP", "("):
            inner = self.parse_expr()
            self.expect("OP", ")")
            return inner
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
