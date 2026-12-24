def isTruthy(value):
    return value is not None and value is not False

def isEqual(left, right):
    # In Python True == 1.0: here values of different types are never equal
    return type(left) == type(right) and left == right
