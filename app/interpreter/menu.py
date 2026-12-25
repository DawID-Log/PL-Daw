import sys

from app.classes.token import Token
from app.interpreter.evaluating_exp.converter import objToString
from app.interpreter.evaluating_exp.evaluate import evaluateExpression
from app.interpreter.runtime_error.runtime_error import InterpreterError, SYNTAX_ERROR_CODE
from app.interpreter.scanner import scanner
from app.utility.command_type import CommandType


def sorterMenu(command, file_contents):
    if command == CommandType.TOKENIZE.value:
        tokens: list[Token] = scanner.startScanner(file_contents)
        for token in tokens:
            print(token.msg)
            if token.error: exit(SYNTAX_ERROR_CODE)
    elif command == CommandType.EVALUATE.value:
        *tokens, endOfFile = scanner.startScanner(file_contents)
        if endOfFile.error: exit(SYNTAX_ERROR_CODE)
        try:
            print(objToString(evaluateExpression(tokens)))
        except InterpreterError as error:
            print(f"Error: {error}", file=sys.stderr)
            exit(error.exitCode)
    elif command == CommandType.PARSE.value:
        return
