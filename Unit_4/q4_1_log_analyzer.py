# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOGS = [
    "2026-12-18 09:00:02 INFO Server startup sequence initiated on port 8080",
    "2026-12-18 09:00:05 INFO Database connection pool initialized with 10 workers",
    "2026-12-18 09:01:12 INFO Authentication service connected to database cluster",
    "2026-12-18 09:03:45 WARNING High memory usage detected in cache service node",
    "2026-12-18 09:05:10 INFO User login request processed by authentication service",
    "2026-12-18 09:07:22 ERROR Database query timeout while fetching order records",
    "2026-12-18 09:07:25 WARNING Retry scheduled for failed database query request",
    "2026-12-18 09:08:01 INFO Database query retry succeeded on secondary replica",
    "2026-12-18 09:10:19 INFO API gateway routed payment request to billing service",
    "2026-12-18 09:12:44 ERROR Payment gateway connection refused during checkout request",
    "2026-12-18 09:13:02 WARNING Fallback payment retry queued by billing service",
    "2026-12-18 09:14:30 INFO Billing service completed fallback payment request",
    "2026-12-18 09:16:08 INFO Static asset cache refreshed by worker service",
    "2026-12-18 09:18:55 WARNING Slow response latency observed on search endpoint",
    "2026-12-18 09:20:11 ERROR Disk quota threshold exceeded on log storage volume",
    "2026-12-18 09:21:00 INFO Log rotation worker archived compressed server snapshots",
    "2026-12-18 09:23:17 INFO Health check request passed for authentication service",
    "2026-12-18 09:25:40 WARNING Rate limit threshold approached by client request",
    "2026-12-18 09:27:04 ERROR Unauthorized token signature rejected by authentication service",
    "2026-12-18 09:29:15 INFO Session cleanup worker purged expired cache entries",
    "2026-12-18 09:31:50 INFO Metrics exporter pushed telemetry snapshot to server monitor",
    "2026-12-18 09:34:12 WARNING Database connection pool utilization reached eighty percent",
    "2026-12-18 09:36:05 INFO Auto scaler provisioned two additional database workers",
    "2026-12-18 09:38:00 INFO Scheduled backup service verified database snapshot integrity",
]


def generate_sample_log(log_path: Path) -> None:
    """Write sample server.log (>= 20 lines) using 'w' mode and a context manager."""
    with open(log_path, mode="w", encoding="utf-8") as fp:
        for entry in SAMPLE_LOGS:
            fp.write(entry + "\n")


def parse_log_file(log_path: Path) -> dict:
    """Read server.log in 'r' mode and compute line, word, character, severity, and word-frequency stats."""
    total_lines = 0
    total_words = 0
    total_chars = 0
    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    message_word_counter: Counter[str] = Counter()

    with open(log_path, mode="r", encoding="utf-8") as fp:
        for line in fp:
            total_lines += 1
            total_chars += len(line)
            tokens = line.strip().split()
            total_words += len(tokens)

            # Format: YYYY-MM-DD HH:MM:SS LEVEL Message...
            if len(tokens) >= 4:
                level = tokens[2]
                if level in severity_counts:
                    severity_counts[level] += 1
                message_text = " ".join(tokens[3:]).lower()
                words = re.findall(r"[a-z]+", message_text)
                message_word_counter.update(words)

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity_counts": severity_counts,
        "top_5_words": message_word_counter.most_common(5),
    }


def write_report_and_audit(stats: dict, report_path: Path, audit_path: Path) -> str:
    """Write formatted analysis to report.txt ('w') and append timestamp to audit.txt ('a')."""
    exec_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sev = stats["severity_counts"]

    report_lines = [
        "=" * 64,
        "         SERVER LOG ANALYZER - SUMMARY REPORT (Q4.1)",
        "=" * 64,
        f"Source Log File   : {LOG_FILE.name}",
        f"Generated At      : {exec_time}",
        "-" * 64,
        "1. FILE VOLUME METRICS",
        f"   Total Lines      : {stats['total_lines']}",
        f"   Total Words      : {stats['total_words']}",
        f"   Total Characters : {stats['total_chars']}",
        "",
        "2. SEVERITY LEVEL BREAKDOWN",
        f"   INFO             : {sev['INFO']}",
        f"   WARNING          : {sev['WARNING']}",
        f"   ERROR            : {sev['ERROR']}",
        "",
        "3. TOP 5 MOST FREQUENT MESSAGE WORDS",
    ]
    for rank, (word, count) in enumerate(stats["top_5_words"], start=1):
        report_lines.append(f"   #{rank}. {word:<18} -> {count} occurrences")
    report_lines.append("=" * 64)

    report_text = "\n".join(report_lines) + "\n"

    with open(report_path, mode="w", encoding="utf-8") as rpt_fp:
        rpt_fp.write(report_text)

    audit_entry = (
        f"[{exec_time}] Analyzed {LOG_FILE.name} ({stats['total_lines']} lines, "
        f"INFO={sev['INFO']}, WARNING={sev['WARNING']}, ERROR={sev['ERROR']}) -> Wrote {REPORT_FILE.name}\n"
    )
    with open(audit_path, mode="a", encoding="utf-8") as aud_fp:
        aud_fp.write(audit_entry)

    return report_text


def main() -> None:
    generate_sample_log(LOG_FILE)
    stats = parse_log_file(LOG_FILE)
    report_text = write_report_and_audit(stats, REPORT_FILE, AUDIT_FILE)
    print(report_text)
    print(f"Files updated in {BASE_DIR.name}/: {LOG_FILE.name}, {REPORT_FILE.name}, {AUDIT_FILE.name}")


if __name__ == "__main__":
    main()
