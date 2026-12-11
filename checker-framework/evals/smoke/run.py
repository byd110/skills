"""Run the published smoke judgments with the CF 4.5.0 distribution on JDK 21."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile


FIXTURES = Path(__file__).resolve().parent
PROCESSOR = "org.checkerframework.common.subtyping.SubtypingChecker"


def run(command):
    return subprocess.run(
        command,
        cwd=FIXTURES,
        env={**os.environ, "LC_ALL": "C"},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


def check_fixture(command, filename, judgments):
    result = run([*command, filename])
    lines = result.stdout.strip().splitlines()
    trace = f"Processor {PROCESSOR} matches "
    activated = any(line.startswith(trace) for line in lines)
    diagnostics = [line for line in lines if not line.startswith(trace)]
    # javac's raw diagnostic format includes a column. The oracle specifies a line.
    diagnostics = [re.sub(r"^(\w+\.java:\d+):\d+:", r"\1:", line) for line in diagnostics]
    source = (FIXTURES / filename).read_text().splitlines()
    expected = []
    for example, key in judgments.items():
        sites = [i for i, text in enumerate(source, 1) if text.endswith("// " + example)]
        if len(sites) != 1:
            raise SystemExit(f"Expected one {example} site in {filename}, found {len(sites)}")
        if key:
            expected.append(f"{filename}:{sites[0]}: compiler.err.proc.messager: [{key}]")
    error_count = len(expected)
    if error_count:
        expected.append("1 error" if error_count == 1 else f"{error_count} errors")
    expected_exit = 1 if error_count else 0
    if not activated or result.returncode != expected_exit or diagnostics != expected:
        raise SystemExit(f"{filename} failed its oracle (exit {result.returncode})\n{result.stdout}")
    print(f"{filename} passed with {error_count} expected errors and a processor trace")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("distribution", type=Path, help="unpacked checker-framework-4.5.0 directory")
    dist = parser.parse_args().distribution.resolve() / "checker" / "dist"
    with tempfile.TemporaryDirectory() as output:
        qualifiers = dist / "checker-qual.jar"
        classpath = os.pathsep.join([output, str(qualifiers)])
        plain = ["javac", "-proc:none", "-d", output, "-cp", classpath]
        control = run([*plain, "AnyText.java", "EmptyText.java", "Accepted.java", "Rejected.java"])
        if control.returncode or control.stdout.strip():
            raise SystemExit(f"Plain Java control failed\n{control.stdout}")
        print("Both clients compile with processing disabled", flush=True)
        checker = [
            "java", "-jar", dist / "checker.jar", "-cp", classpath, "-d", output,
            "-processor", PROCESSOR, "-Aquals=smoke.AnyText,smoke.EmptyText",
            "-Anomsgtext", "-XprintProcessorInfo", "-XDrawDiagnostics",
        ]
        check_fixture(checker, "Rejected.java", {
            "E-NARROW": "assignment", "E-TEXT": "assignment", "E-SPACE": "assignment",
        })
        check_fixture(checker, "Accepted.java", {"E-WIDEN": None, "E-EMPTY": None})


if __name__ == "__main__":
    main()
