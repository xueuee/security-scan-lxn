import json
import os
from pathlib import Path

REPORT = Path("pip-audit-report.json")
initials = os.getenv("STUDENT_INITIALS", "NOT-SET")
summary_file = os.getenv("GITHUB_STEP_SUMMARY")

lines = [f"## SCA summary - {initials}", ""]

if not REPORT.exists():
    lines.append("No pip-audit report was produced.")
else:
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    deps = data["dependencies"] if isinstance(data, dict) else data

    rows = []
    for dep in deps:
        for vuln in dep.get("vulns", []):
            rows.append(
                (
                    dep.get("name", "?"),
                    dep.get("version", "?"),
                    vuln.get("id", "?"),
                    ", ".join(vuln.get("aliases", [])) or "-",
                    ", ".join(vuln.get("fix_versions", [])) or "none listed",
                )
            )

    lines.append(f"- Packages checked: {len(deps)}")
    lines.append(f"- Vulnerable packages: {len({row[0] for row in rows})}")
    lines.append(f"- Known vulnerabilities: {len(rows)}")
    lines.append("")

    if rows:
        lines.append("| Package | Version | Advisory | Aliases | Fix versions |")
        lines.append("| --- | --- | --- | --- | --- |")
        for row in rows:
            lines.append("| " + " | ".join(row) + " |")
    else:
        lines.append("No known vulnerabilities were reported.")

text = "\n".join(lines) + "\n"
print(text)

if summary_file:
    with open(summary_file, "a", encoding="utf-8") as handle:
        handle.write(text)
