import csv
from collections import Counter
from pathlib import Path

log_path = Path(__file__).with_name("auth.log")
failure_counts = Counter()
threshold = 3

with log_path.open(encoding="utf-8-sig") as log_file:
    for line_number, line in enumerate(log_file, start=1):
        parts = line.split()
        if not parts:
            continue
        if len(parts) != 4:
            print(f"Skipped line {line_number}: expected four values.")
            continue
        timestamp, result, username, ip_address = parts
        if result == "FAILED":
            failure_counts[ip_address] += 1

print("Failed sign-ins by IP address:")
for ip_address, count in failure_counts.most_common():
    flag_status = "FLAGGED" if count >= threshold else "below threshold"
    print(f"{ip_address} | failed sign-ins: {count} | {flag_status}")
report_path = Path(__file__).with_name("summary.csv")
with report_path.open("w", newline="", encoding="utf-8") as report_file:
    writer = csv.writer(report_file)
    writer.writerow(["ip_address", "failed_signins", "flagged"])
    for ip_address, count in failure_counts.most_common():
        writer.writerow([ip_address, count, count >= threshold])

print(f"CSV report saved to: {report_path.name}")