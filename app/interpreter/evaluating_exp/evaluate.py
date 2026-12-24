from app.classes.token import Token
from app.interpreter.evaluating_exp.binary_operators import evaluateBinaryOperator
from app.interpreter.evaluating_exp.unary_operators import evaluateUnaryOperator
from app.interpreter.runtime_error.runtime_error import InterpreterError, SyntaxProblem
from app.utility.token_type import TokenType

# From the weakest to the strongest: operators on the same line are evaluated from left to right
BINARY_PRECEDENCE = [
    [TokenType.EQUAL_EQUAL.name, TokenType.BANG_EQUAL.name],
    [TokenType.GREATER.name, TokenType.GREATER_EQUAL.name, TokenType.LESS.name, TokenType.LESS_EQUAL.name],
    [TokenType.PLUS.name, TokenType.MINUS.name],
    [TokenType.STAR.name, TokenType.SLASH.name],
]
UNARY_OPERATORS = [TokenType.MINUS.name, TokenType.BANG.name]
CONSTANTS = {TokenType.TRUE.name: True, TokenType.FALSE.name: False, TokenType.NIL.name: None}


class ExpressionEvaluator:
    """Evaluates one expression by recursive descent: each level reads the stronger one first."""

    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0

    def evaluate(self):
        result = self.readBinary(0)
        self.takeIf([TokenType.SEMICOLON.name])
        if self.position < len(self.tokens):
            raise SyntaxProblem(f"Unexpected '{self.tokens[self.position].lexeme}'.")
        return result

    def takeIf(self, types):
        if self.position < len(self.tokens) and self.tokens[self.position].type in types:
            self.position += 1
            return self.tokens[self.position - 1]
        return None

    def readBinary(self, level):
        if level == len(BINARY_PRECEDENCE):
            return self.readUnary()
        result = self.readBinary(level + 1)
        while operator := self.takeIf(BINARY_PRECEDENCE[level]):
            result = evaluateBinaryOperator(operator.type, result, self.readBinary(level + 1))
        return result

    def readUnary(self):
        if operator := self.takeIf(UNARY_OPERATORS):
            return evaluateUnaryOperator(operator.type, self.readUnary())
        return self.readPrimary()

    def readPrimary(self):
        if self.position == len(self.tokens):
            raise SyntaxProblem("Expect expression.")
        token = self.tokens[self.position]
        self.position += 1
        if token.type == TokenType.NUMBER.name:
            return float(token.lexeme)
        if token.type == TokenType.STRING.name:
            return token.lexeme
        if token.type in CONSTANTS:
            return CONSTANTS[token.type]
        if token.type == TokenType.IDENTIFIER.name:
            raise InterpreterError(f"Undefined variable '{token.lexeme}'.")
        if token.type == TokenType.LEFT_PAREN.name:
            result = self.readBinary(0)
            if not self.takeIf([TokenType.RIGHT_PAREN.name]):
                raise SyntaxProblem("Expect ')' after expression.")
            return result
        raise SyntaxProblem(f"Unexpected '{token.lexeme}'.")


def evaluateExpression(tokens: list[Token]):
    return ExpressionEvaluator(tokens).evaluate()
