import csv
import io
import json
from typing import Any


def report_to_json(report: dict[str, Any]) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False)


def report_to_csv(report: dict[str, Any]) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Type", "Identifier", "Category", "Level", "Title", "Text", "Page"])
    for clause in report.get("clauses", []):
        writer.writerow(["Clause", clause["clause_id"], clause["category"], "", clause["section_title"], clause["text"], clause.get("page_number")])
    for finding in report.get("findings", []):
        writer.writerow(["Risk", finding["risk_id"], finding["risk_category"], finding["risk_level"], finding["risk_title"], finding["evidence"], finding.get("page_number")])
    return output.getvalue().encode("utf-8-sig")
