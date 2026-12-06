"""Turn a Rules policy file into Python objects.

load_policy(path) parses the file and returns a Program holding the rules,
labelings, validations, and assets. Raises PolicyError on any syntax error.
"""
import re
import sys
from dataclasses import dataclass, field

from antlr4 import CommonTokenStream, FileStream
from antlr4.error.ErrorListener import ErrorListener

if "." in __name__:
    from .RulesLexer import RulesLexer
    from .RulesParser import RulesParser
    from .RulesVisitor import RulesVisitor
else:
    from RulesLexer import RulesLexer
    from RulesParser import RulesParser
    from RulesVisitor import RulesVisitor


# ---------- Objects the visitor produces ----------

@dataclass
class FreshnessGuard:
    hours: float          # newest reading must be within this many hours


@dataclass
class IntervalGuard:
    seconds: float        # expected gap between readings
    tolerance: float


@dataclass
class FlowRule:
    name: str
    asset: str            # ON "..."
    sensor: str           # WATCH "..."
    flow_field: str       # first string after USING LABELS OF
    power_field: str      # second string after AND
    window_readings: float  # AVERAGE OVER n READINGS
    below: float          # BELOW limit
    consecutive: int      # FOR n IN A ROW
    guards: list = field(default_factory=list)


@dataclass
class Labeling:
    flow_field: str       # LABEL "flow_field" USING "power_field"
    power_field: str


@dataclass
class Validation:
    pass                  # VALIDATE FAILURE_CODE AGAINST CATALOG


@dataclass
class AssetStatement:
    name: str
    modes: list
    source: str | None = None
    exhaustive: bool | None = None


@dataclass
class Program:
    rules: list = field(default_factory=list)
    labelings: list = field(default_factory=list)
    validations: list = field(default_factory=list)
    assets: list = field(default_factory=list)


# ---------- Helpers ----------

def _text(tok):
    """STRING token -> Python str without the quotes."""
    return re.sub(r"\\(.)", r"\1", tok.getText()[1:-1])


def _num(tok):
    """NUMBER token -> int when whole, else float."""
    value = float(tok.getText())
    return int(value) if value.is_integer() else value


# ---------- The visitor ----------

class PolicyVisitor(RulesVisitor):
    def visitProgram(self, ctx):
        program = Program()
        for stmt in ctx.statement():
            obj = self.visit(stmt)
            if isinstance(obj, FlowRule):
                program.rules.append(obj)
            elif isinstance(obj, Labeling):
                program.labelings.append(obj)
            elif isinstance(obj, Validation):
                program.validations.append(obj)
            elif isinstance(obj, AssetStatement):
                program.assets.append(obj)
        return program

    def visitStatement(self, ctx):
        # Exactly one child: a rule, labeling, validation, or asset.
        return self.visit(ctx.getChild(0))

    def visitRule(self, ctx):
        strings = ctx.STRING()   # ON, WATCH, OF, AND, in that order
        numbers = ctx.NUMBER()   # readings, below, consecutive
        return FlowRule(
            name=ctx.ID().getText(),
            asset=_text(strings[0]),
            sensor=_text(strings[1]),
            flow_field=_text(strings[2]),
            power_field=_text(strings[3]),
            window_readings=_num(numbers[0]),
            below=_num(numbers[1]),
            consecutive=int(_num(numbers[2])),
            guards=[self.visit(g) for g in ctx.guard()],
        )

    def visitGuard(self, ctx):
        numbers = ctx.NUMBER()
        if ctx.getChild(1).getText() == "FRESH":
            return FreshnessGuard(hours=_num(numbers[0]))
        return IntervalGuard(seconds=_num(numbers[0]), tolerance=_num(numbers[1]))

    def visitLabeling(self, ctx):
        strings = ctx.STRING()
        return Labeling(flow_field=_text(strings[0]), power_field=_text(strings[1]))

    def visitValidation(self, ctx):
        return Validation()

    def visitAsset(self, ctx):
        name_ctx = ctx.assetName()
        if name_ctx.ID() is not None:
            name = name_ctx.ID().getText()
        else:
            name = _text(name_ctx.STRING())

        source = _text(ctx.source().STRING()) if ctx.source() else None
        exhaustive = (
            ctx.exhaustive().BOOL().getText() == "true" if ctx.exhaustive() else None
        )
        modes = [_text(m.STRING()) for m in ctx.modes().failureMode()]
        return AssetStatement(name=name, modes=modes, source=source, exhaustive=exhaustive)


# ---------- Entry point ----------

class PolicyError(Exception):
    pass


class _Raise(ErrorListener):
    def syntaxError(self, recognizer, sym, line, col, msg, e):
        raise PolicyError(f"line {line}:{col} {msg}")


def load_policy(path):
    lexer = RulesLexer(FileStream(str(path), encoding="utf-8"))
    lexer.removeErrorListeners()
    lexer.addErrorListener(_Raise())
    parser = RulesParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(_Raise())
    return PolicyVisitor().visit(parser.program())


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(f"== {p}")
        program = load_policy(p)
        for group in (program.rules, program.labelings, program.validations, program.assets):
            for item in group:
                print(item)