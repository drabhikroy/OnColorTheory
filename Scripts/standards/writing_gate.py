"""
House writing standards check.

Two parts. The shared rules (no em or en dashes, no contractions, no blocked
words, the derivation sense of "drawn", American spelling) come from
house-standards/, the copy every app carries, with this app's settings in
standards.config.json. The rule below is On Color Theory's own: a comment
describes the code as it is now, so a comment that narrates history or a
version is reported.

Exit status is non-zero on any finding, so this runs as a build gate.
"""

import os
import re
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
EXTENSIONS = (".swift", ".md", ".sh", ".json", ".plist", ".py", ".html", ".svg")
# A local build copies a dependency's own resource bundle into Build/, and
# its scripts are someone else's code, not this project's comments.
SKIP_DIRS = {".git", ".build", "dist", "Build", "DerivedData", "house-standards"}
# License texts and third-party notices are reproduced word for word, and
# this file names the words it looks for.
SKIP_FILES = {"THIRD_PARTY_NOTICES.md", "OFL.txt", "SwiftMath-LICENSE.txt",
              "LICENSE.md", "LICENSE", "LICENSE.txt", "writing_gate.py"}

HISTORICAL = re.compile(
    r"^\s*(?://|///|#\s)\s*.*\b(?:previously|formerly|used to|no longer|as of \d|"
    r"legacy|deprecated|TODO|FIXME|HACK|XXX|v\d+\.\d+|version \d+\.\d+)\b",
    re.IGNORECASE,
)


def historical_comments():
    for root, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            if name in SKIP_FILES or not name.endswith(EXTENSIONS):
                continue
            path = os.path.join(root, name)
            relative = os.path.relpath(path, ROOT)
            for number, line in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
                if HISTORICAL.match(line):
                    yield "%s:%d: historical comment '%s'" % (relative, number, line.strip()[:110])


def main():
    runner = os.path.join(ROOT, "house-standards", "standards.py")
    shared = subprocess.run([sys.executable, runner, "--root", ROOT], capture_output=True, text=True)
    findings = [line for line in shared.stdout.splitlines() if not re.fullmatch(r"\d+ findings", line)]
    if shared.returncode not in (0, 1):
        findings.append("house-standards runner failed: " + shared.stderr.strip())
    findings.extend(historical_comments())
    for finding in findings:
        print(finding)
    print()
    if findings:
        print("%d findings" % len(findings))
        return 1
    print("Writing standards pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
