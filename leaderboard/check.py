"""Read-only, offline publication check. Python 3.12, standard library only."""
import unittest

from .build import ROOT, outputs
from scaling.render import files
from alignment.report import HERE as VIEWS, read, render


def main():
    for path,expected in [*files(),(VIEWS/"tables.md",render(read())),*outputs()]:
        if not path.is_file() or path.read_text(encoding="utf8") != expected:
            raise SystemExit(f"Outdated {path.name}. See leaderboard/CONTRIBUTING.md")
    suite=unittest.TestSuite()
    loader=unittest.TestLoader()
    for pattern in ("test_alignment.py","test_leaderboard.py","test_scaling.py"):
        tests=loader.discover(str(ROOT/"tests"),pattern=pattern)
        for module in tests:
            for case in module:
                # Torch-specific functional checks run in the full test suite.
                if case.countTestCases() and next(iter(case)).__class__.__name__!="Numerical":
                    suite.addTest(case)
    if suite.countTestCases() < 13:
        raise SystemExit("Missing checks")
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise SystemExit(1)


if __name__=="__main__":
    main()
