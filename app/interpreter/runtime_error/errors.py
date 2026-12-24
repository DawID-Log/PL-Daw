from app.interpreter.runtime_error.runtime_error import InterpreterError

def isNumber(value):
    return isinstance(value, float)

def checkNumberOperand(value):
    if not isNumber(value):
        raise InterpreterError("Operand must be a number.")

def checkNumberOperands(left, right):
    if not (isNumber(left) and isNumber(right)):
        raise InterpreterError("Operands must be numbers.")

def checkSumOperands(left, right):
    areStrings = isinstance(left, str) and isinstance(right, str)
    if not areStrings and not (isNumber(left) and isNumber(right)):
        raise InterpreterError("Operands must be two numbers or two strings.")

def checkDivisor(value):
    if value == 0:
        raise InterpreterError("Division by zero.")
