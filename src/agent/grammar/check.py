import sys
from antlr4 import FileStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener
from RulesLexer import RulesLexer
from RulesParser import RulesParser


class Counter(ErrorListener):
    def __init__(self):
        self.errors = 0

    def syntaxError(self, recognizer, sym, line, col, msg, e):
        self.errors += 1
        print(f"  line {line}:{col} {msg}")


def check(path):
    counter = Counter()
    lexer = RulesLexer(FileStream(path, encoding="utf-8"))
    lexer.removeErrorListeners()
    lexer.addErrorListener(counter)
    parser = RulesParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(counter)
    parser.program()
    print(f"{path}: syntax errors: {counter.errors}")
    return counter.errors


if __name__ == "__main__":
    bad = sum(check(p) for p in sys.argv[1:])
    sys.exit(1 if bad else 0)