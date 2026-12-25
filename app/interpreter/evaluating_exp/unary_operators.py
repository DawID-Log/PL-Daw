from app.interpreter.evaluating_exp.boolean import isTruthy
from app.interpreter.runtime_error.errors import checkNumberOperand
from app.utility.token_type import TokenType

def evaluateUnaryOperator(operatorType, value):
    if operatorType == TokenType.BANG.name:
        return not isTruthy(value)
    checkNumberOperand(value)
    return -value
