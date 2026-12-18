# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import html
import json
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "students_records.csv"
JSON_FILE = BASE_DIR / "cleaned_students.json"
XML_FILE = BASE_DIR / "cleaned_students.xml"
HTML_FILE = BASE_DIR / "students_report.html"

SCORE_THRESHOLD = 75.0

SAMPLE_RECORDS = [
    {"ID": "STU101", "Name": "Abhishek Singh", "Branch": "CSE", "Score": 92.5, "Status": "Active"},
    {"ID": "STU102", "Name": "Priya Sharma", "Branch": "AI-DS", "Score": 88.0, "Status": "Active"},
    {"ID": "STU103", "Name": "Rohan Verma", "Branch": "ECE", "Score": 67.5, "Status": "Active"},
    {"ID": "STU104", "Name": "Ananya Iyer", "Branch": "CSE", "Score": 81.0, "Status": "Active"},
    {"ID": "STU105", "Name": "Kabir Nair", "Branch": "ECE", "Score": 76.5, "Status": "Active"},
    {"ID": "STU106", "Name": "Meera Patel", "Branch": "AI-DS", "Score": 94.0, "Status": "Active"},
    {"ID": "STU107", "Name": "Siddharth Rao", "Branch": "CSE", "Score": 72.0, "Status": "Inactive"},
    {"ID": "STU108", "Name": "Neha Kulkarni", "Branch": "ECE", "Score": 84.5, "Status": "Active"},
    {"ID": "STU109", "Name": "Aarav Gupta", "Branch": "AI-DS", "Score": 69.0, "Status": "Active"},
    {"ID": "STU110", "Name": "Divya Menon", "Branch": "CSE", "Score": 89.5, "Status": "Active"},
    {"ID": "STU111", "Name": "Harsh Vardhan", "Branch": "AI-DS", "Score": 78.5, "Status": "Active"},
    {"ID": "STU112", "Name": "Pooja Deshmukh", "Branch": "ECE", "Score": 74.0, "Status": "Inactive"},
]


def write_source_csv(csv_path: Path) -> None:
    """Create source CSV dataset with 12 student records."""
    fieldnames = ["ID", "Name", "Branch", "Score", "Status"]
    with open(csv_path, mode="w", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(fp, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(SAMPLE_RECORDS)


def extract_and_transform(csv_path: Path, threshold: float) -> tuple[list[dict], dict, list[dict]]:
    """Read CSV, compute per-branch summary statistics, and filter records above threshold."""
    records: list[dict] = []
    grouped_scores: dict[str, list[float]] = {}

    with open(csv_path, mode="r", newline="", encoding="utf-8") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            cleaned = {
                "ID": row["ID"].strip(),
                "Name": row["Name"].strip(),
                "Branch": row["Branch"].strip(),
                "Score": round(float(row["Score"]), 2),
                "Status": row["Status"].strip(),
            }
            records.append(cleaned)
            grouped_scores.setdefault(cleaned["Branch"], []).append(cleaned["Score"])

    group_summary = {}
    for branch, scores in sorted(grouped_scores.items()):
        group_summary[branch] = {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": round(min(scores), 2),
            "max": round(max(scores), 2),
        }

    filtered_records = [
        rec for rec in records
        if rec["Score"] >= threshold and rec["Status"].lower() == "active"
    ]
    return records, group_summary, filtered_records


def export_json(json_path: Path, summary: dict, filtered: list[dict]) -> None:
    """Export summary statistics and filtered records to a formatted JSON file."""
    payload = {
        "pipeline": "Student Structured Data ETL",
        "filter_criteria": {"min_score": SCORE_THRESHOLD, "status": "Active"},
        "qualified_count": len(filtered),
        "branch_summary_statistics": summary,
        "qualified_records": filtered,
    }
    with open(json_path, mode="w", encoding="utf-8") as fp:
        json.dump(payload, fp, indent=2)


def export_xml(xml_path: Path, summary: dict, filtered: list[dict]) -> None:
    """Export summary statistics and filtered records to a structured XML file."""
    root = ET.Element("ETLReport", threshold=str(SCORE_THRESHOLD), status="Active")

    summary_el = ET.SubElement(root, "BranchSummaries")
    for branch, metrics in summary.items():
        b_el = ET.SubElement(summary_el, "Branch", name=branch)
        for key, val in metrics.items():
            child = ET.SubElement(b_el, key.capitalize())
            child.text = str(val)

    records_el = ET.SubElement(root, "QualifiedStudents", count=str(len(filtered)))
    for rec in filtered:
        stu_el = ET.SubElement(records_el, "Student", id=rec["ID"])
        for field in ("Name", "Branch", "Score", "Status"):
            f_el = ET.SubElement(stu_el, field)
            f_el.text = str(rec[field])

    ET.indent(root, space="  ")
    tree = ET.ElementTree(root)
    tree.write(xml_path, encoding="utf-8", xml_declaration=True)


def export_html(html_path: Path, summary: dict, filtered: list[dict]) -> None:
    """Export styled HTML table report for summary statistics and filtered records."""
    summary_rows = "\n".join(
        f"<tr><td>{html.escape(branch)}</td><td>{m['count']}</td>"
        f"<td>{m['mean']:.2f}</td><td>{m['min']:.2f}</td><td>{m['max']:.2f}</td></tr>"
        for branch, m in summary.items()
    )
    student_rows = "\n".join(
        f"<tr><td>{html.escape(r['ID'])}</td><td>{html.escape(r['Name'])}</td>"
        f"<td>{html.escape(r['Branch'])}</td><td>{r['Score']:.2f}</td>"
        f"<td><span class='badge'>{html.escape(r['Status'])}</span></td></tr>"
        for r in filtered
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Structured Data ETL Report (Q4.2)</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 32px; color: #1e293b; background: #f8fafc; }}
    h1 {{ color: #0f172a; margin-bottom: 4px; }}
    p.meta {{ color: #475569; margin-top: 0; }}
    h2 {{ color: #1d4ed8; margin-top: 28px; font-size: 1.15rem; }}
    table {{ border-collapse: collapse; width: 100%; max-width: 820px; background: #ffffff; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
    th, td {{ border: 1px solid #e2e8f0; padding: 10px 14px; text-align: left; }}
    th {{ background: #1e3a8a; color: #ffffff; font-weight: 600; }}
    tr:nth-child(even) {{ background: #f1f5f9; }}
    .badge {{ background: #dcfce7; color: #166534; padding: 2px 8px; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }}
  </style>
</head>
<body>
  <h1>Structured Data ETL Pipeline Report</h1>
  <p class="meta">Author: Abhishek Singh (RU-25-10061) | Filter: Active students with Score &ge; {SCORE_THRESHOLD}</p>

  <h2>1. Branch-Wise Summary Statistics (All Records)</h2>
  <table>
    <thead>
      <tr><th>Branch</th><th>Count</th><th>Mean Score</th><th>Min Score</th><th>Max Score</th></tr>
    </thead>
    <tbody>
      {summary_rows}
    </tbody>
  </table>

  <h2>2. Qualified Student Records ({len(filtered)} Selected)</h2>
  <table>
    <thead>
      <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    </thead>
    <tbody>
      {student_rows}
    </tbody>
  </table>
</body>
</html>
"""
    with open(html_path, mode="w", encoding="utf-8") as fp:
        fp.write(doc)


def main() -> None:
    write_source_csv(CSV_FILE)
    all_records, summary, filtered = extract_and_transform(CSV_FILE, SCORE_THRESHOLD)
    export_json(JSON_FILE, summary, filtered)
    export_xml(XML_FILE, summary, filtered)
    export_html(HTML_FILE, summary, filtered)

    print("=" * 68)
    print("       STRUCTURED DATA ETL PIPELINE REPORT (Q4.2)")
    print("=" * 68)
    print(f"Total Input CSV Records   : {len(all_records)}")
    print(f"Qualified Filtered Records: {len(filtered)} (Active & Score >= {SCORE_THRESHOLD})")
    print("\nBranch-Wise Summary Statistics:")
    for branch, m in summary.items():
        print(
            f"  {branch:<8} -> Count: {m['count']}, Mean: {m['mean']:.2f}, "
            f"Min: {m['min']:.2f}, Max: {m['max']:.2f}"
        )
    print("\nExported Artifacts:")
    for path in (CSV_FILE, JSON_FILE, XML_FILE, HTML_FILE):
        print(f"  - {path.name}")
    print("=" * 68)


if __name__ == "__main__":
    main()
