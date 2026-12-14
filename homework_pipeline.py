import os
import re
from lab_helpers import ask, check, skill


def fix_bugs(file):
    """Use the bug-fixer skill and the saved bug reports to fix the file."""
    name = file.replace(".py", "")
    report_path = f"reports/{name}.md"
    if not os.path.exists(report_path):
        return check("bug reports found", False, f'run find_bugs("{file}") first')

    code = open(file).read()
    reports = open(report_path).read()
    reply = ask(skill("bug-fixer"), f"## Bug reports\n{reports}\n\n## File {file}\n{code}", max_new_tokens=1200)

    m = re.search(r"`{3}(?:python)?\n(.*?)`{3}", reply, re.S)
    fixed = (m.group(1) if m else reply).strip() + "\n"

    with open(file, "w") as f:
        f.write(fixed)
    print(fixed)
    return check(f"saved fixed code to {file}", len(fixed.strip()) > 0)
