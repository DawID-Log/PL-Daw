import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def runProgram(command, source):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "source.daw"
        path.write_text(source, encoding="utf-8")
        return subprocess.run([sys.executable, "-m", "app.main", command, str(path)], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")


class EvaluateTest(unittest.TestCase):
    def assertResults(self, cases):
        for source, expected in cases.items():
            with self.subTest(source):
                self.assertEqual(runProgram("evaluate", source).stdout, expected + "\n")

    def assertFailures(self, cases, exitCode):
        for source, message in cases.items():
            with self.subTest(source):
                result = runProgram("evaluate", source)
                self.assertEqual((result.stdout, result.returncode), ("", exitCode))
                self.assertIn(message, result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def testPrecedence(self):
        self.assertResults({"2 + 3 * 4": "14", "2 * 3 + 4": "10", "7 - 2 - 1": "4", "10 / 4 * 2": "5", "1 - 1 + 4": "4"})

    def testBrackets(self):
        self.assertResults({"(2 + 3) * 4": "20", "2 * (3 + 4)": "14", "((1 + 2))": "3", "2 * (3 + (4 - 1)) / 3": "4"})

    def testDecimals(self):
        self.assertResults({"2.5 + 1": "3.5", "2 + 0.5": "2.5", "10 / 4": "2.5", "200.00": "200"})

    def testUnary(self):
        self.assertResults({"-5": "-5", "-5 + 2": "-3", "2 * -(3 + 1)": "-8", "!true": "false", "!!30": "true", "!nil": "true"})

    def testComparisonsAndStrings(self):
        self.assertResults({"3 > 2": "true", "1 + 1 == 2": "true", "(true) != false": "true", "1 == true": "false", '"ciao" + "mondo"': "ciaomondo", '"5" == 5': "false"})

    def testLiterals(self):
        self.assertResults({"5": "5", "true": "true", "nil": "nil", '"ciao"': "ciao", "5; // comment": "5"})

    def testSyntaxErrors(self):
        self.assertFailures({"2 +": "Expect expression.", "(2 + 3": "Expect ')'", "2 + 3)": "Unexpected ')'", "2 3": "Unexpected '3'", "2,5 + 1": "Unexpected ','", "5 ?": "Unexpected character: ?", '"ciao': "Unterminated string."}, 65)

    def testRuntimeErrors(self):
        self.assertFailures({"10 / (5 - 5)": "Division by zero.", '2 + "a"': "two numbers or two strings", '-"a"': "Operand must be a number.", "true > 1": "Operands must be numbers.", "abc": "Undefined variable 'abc'."}, 70)


class TokenizeTest(unittest.TestCase):
    def testNumbersAreReadInOrder(self):
        self.assertEqual(runProgram("tokenize", "2 + 0.50").stdout, "NUMBER 2 2.0\nPLUS + null\nNUMBER 0.50 0.5\nEOF  null\n")

    def testUnexpectedCharacter(self):
        result = runProgram("tokenize", "(#)")
        self.assertEqual(result.stdout, "LEFT_PAREN ( null\nRIGHT_PAREN ) null\nEOF  null\n")
        self.assertEqual((result.returncode, result.stderr), (65, "[line 1] Error: Unexpected character: #\n"))


if __name__ == "__main__":
    unittest.main()
