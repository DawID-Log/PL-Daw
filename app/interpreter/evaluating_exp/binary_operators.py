from app.interpreter.evaluating_exp.boolean import isEqual
from app.interpreter.runtime_error.errors import checkDivisor, checkNumberOperands, checkSumOperands
from app.utility.token_type import TokenType

def evaluateBinaryOperator(operatorType, left, right):
    if operatorType == TokenType.EQUAL_EQUAL.name:
        return isEqual(left, right)
    if operatorType == TokenType.BANG_EQUAL.name:
        return not isEqual(left, right)
    if operatorType == TokenType.PLUS.name:
        checkSumOperands(left, right)
        return left + right

    checkNumberOperands(left, right)
    if operatorType == TokenType.MINUS.name:
        return left - right
    if operatorType == TokenType.STAR.name:
        return left * right
    if operatorType == TokenType.SLASH.name:
        checkDivisor(right)
        return left / right
    if operatorType == TokenType.GREATER.name:
        return left > right
    if operatorType == TokenType.GREATER_EQUAL.name:
        return left >= right
    if operatorType == TokenType.LESS.name:
        return left < right
    return left <= right
