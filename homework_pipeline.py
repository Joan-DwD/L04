"""Homework pipeline: bug-finder -> test-writer -> bug-fixer -> pytest verification -> report table."""
import os
import re

from lab_helpers import ask, check, find_bugs, sh, skill, split_reports, write_tests


EXERCISES_META = [
    ("is_odd", "1 - Easy", "Wrong operator (`== 0` instead of `== 1`)"),
    ("is_free_shipping", "2 - Easy-Medium", "Boundary error (`>` instead of `>=`)"),
    ("safe_divide", "3 - Medium", "Edge case (division by zero when `b == 0`)"),
    ("max_value", "4 - Medium-Hard", "Logic error (`best = 0` fails on all-negative lists)"),
    ("get_account", "5 - Hard (Security)", "SQL injection via f-string"),
]


def _extract_python(text):
    """Extract Python source code from model output, stripping any markdown fences."""
    m = re.search(r"`{3}(?:python)?\n(.*?)`{3}", text, re.S)
    return (m.group(1) if m else text).strip() + "\n"


def _pytest_statuses(file):
    """Run pytest for tests/test_<name>.py and return dict {test_name: PASSED|FAILED|ERROR}."""
    name = file.replace(".py", "")
    out = sh(f"python -m pytest tests/test_{name}.py -q -rA --no-header -p no:cacheprovider")
    statuses = {}
    for line in out.splitlines():
        if line.startswith(("PASSED", "FAILED", "ERROR")):
            status, rest = line.split(" ", 1)
            test_name = rest.split("::")[-1].split(" - ")[0].strip()
            statuses[test_name] = status
    return statuses, out


def fix_bugs(file):
    """Runs skills/bug-fixer/SKILL.md using reports/<name>.md and overwrites <file> with the fixed code."""
    name = file.replace(".py", "")
    report_path = f"reports/{name}.md"
    if not os.path.exists(report_path):
        return check("bug reports found", False, f'run find_bugs("{file}") first')

    code = open(file).read()
    report_text = open(report_path).read()
    prompt = f"## Bug reports\n{report_text}\n\n## Original file: {file}\n```python\n{code}\n```"
    fixed_code = _extract_python(ask(skill("bug-fixer"), prompt, max_new_tokens=1400))

    with open(file, "w") as f:
        f.write(fixed_code)

    print(f"---------------- fixed {file}\n{fixed_code}")
    return check(f"fixed code written to {file}", len(fixed_code.strip()) > 0)


def run_homework_pipeline(file="homework_exercises.py", report_out="reports/homework_report.md"):
    """End-to-end pipeline: find_bugs -> write_tests -> test before fix -> fix_bugs -> test after fix -> Markdown report."""
    name = file.replace(".py", "")

    print("=== 1. Running bug-finder skill ===")
    find_bugs(file)
    reports = split_reports(open(f"reports/{name}.md").read())

    print("\n=== 2. Running test-writer skill ===")
    write_tests(file)

    print("\n=== 3. Running tests BEFORE bug-fixer ===")
    before_status, before_out = _pytest_statuses(file)
    print(before_out)

    print("\n=== 4. Running bug-fixer skill ===")
    fix_bugs(file)

    print("\n=== 5. Running tests AFTER bug-fixer ===")
    after_status, after_out = _pytest_statuses(file)
    print(after_out)

    # Match each function to its bug report & test result
    test_source = open(f"tests/test_{name}.py").read() if os.path.exists(f"tests/test_{name}.py") else ""
    rows = []
    for fn, difficulty, bug_desc in EXERCISES_META:
        found = any(fn in r for r in reports)
        matching_tests = [t for t in after_status if fn in t or _test_calls_fn(test_source, t, fn)]
        if matching_tests:
            t_name = matching_tests[0]
            before_res = before_status.get(t_name, "N/A")
            after_res = after_status.get(t_name, "N/A")
            verdict = "FIXED" if before_res in ("FAILED", "ERROR") and after_res == "PASSED" else "NEEDS REVIEW"
        else:
            t_name = "—"
            before_res = "NO TEST"
            after_res = "NO TEST"
            verdict = "MISSED"
        rows.append((fn, difficulty, bug_desc, "Yes" if found else "No", t_name, before_res, after_res, verdict))

    lines = [
        "# Lab 4 Homework Report: Automated Bug-Finding, Testing, and Fixing",
        "",
        f"Target file: `{file}`  ",
        "Pipeline: `skills/bug-finder/SKILL.md` -> `skills/test-writer/SKILL.md` -> `skills/bug-fixer/SKILL.md` -> `pytest`",
        "",
        "| Function | Difficulty | Bug Type | Bug Found? | Generated Test | Before Fix | After Fix | Result |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        lines.append(f"| `{r[0]}` | {r[1]} | {r[2]} | {r[3]} | `{r[4]}` | {r[5]} | {r[6]} | **{r[7]}** |")

    passed_after = sum(1 for r in rows if r[7] == "FIXED")
    lines += [
        "",
        f"**Summary:** {passed_after}/{len(rows)} bugs automatically found, proven with failing tests, fixed by `bug-fixer`, and verified passing.",
        "",
    ]

    md = "\n".join(lines)
    with open(report_out, "w") as f:
        f.write(md)
    print(f"\n[OK]   Report saved to {report_out}\n")
    print(md)
    return md


def _test_calls_fn(test_source, test_name, fn_name):
    """Return True if the body of def <test_name> references <fn_name>."""
    m = re.search(rf"def {re.escape(test_name)}\b.*?(?=\ndef |\Z)", test_source, re.S)
    return bool(m and re.search(rf"\b{re.escape(fn_name)}\b", m.group(0)))
