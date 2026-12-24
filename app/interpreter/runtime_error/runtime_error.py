SYNTAX_ERROR_CODE = 65
RUNTIME_ERROR_CODE = 70

class InterpreterError(Exception):
    exitCode = RUNTIME_ERROR_CODE

class SyntaxProblem(InterpreterError):
    exitCode = SYNTAX_ERROR_CODE
