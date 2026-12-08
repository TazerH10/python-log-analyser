# Python Log Analyser

A beginner Python project that analyses sample authentication logs, counts failed sign-ins by IP address and exports its findings to a CSV report.

## What it does

- Reads sign-in records from auth.log.
- Counts FAILED sign-ins for each IP address.
- Flags addresses with three or more failures.
- Displays the results in the terminal.
- Saves the results to summary.csv.

The threshold can be changed using the threshold variable in analyse_logs.py.

## Files

- analyse_logs.py — the Python program.
- auth.log — invented sign-in records used for testing.
- summary.csv — the generated report.

## How to run

Requires Python 3. Tested on Windows with Python 3.15.3.

Download and extract the repository. Open Command Prompt in the folder containing the files and run:

```text
python analyse_logs.py
```

The program uses Python's standard library. Each run replaces summary.csv with the latest results.

## Log format

Each line contains four fields separated by spaces:

```text
timestamp result username ip_address
```

Example:

```text
2026-12-08T09:01:00 FAILED admin 198.51.100.23
```

The sample uses SUCCESS and FAILED as sign-in results. Blank lines are ignored. Lines with an incorrect number of fields are skipped with a message.

## Sample findings

| IP address | Failed sign-ins | Flagged |
| --- | --- | --- |
| 198.51.100.23 | 4 | True |
| 192.0.2.10 | 3 | True |
| 203.0.113.8 | 1 | False |

## Testing

Initially, 192.0.2.10 had one failed sign-in and was below the threshold.

I added two more failed sign-ins for that address and ran the program again. Its count increased to three and its flag changed to True in both the terminal output and CSV report.

## Scope

This project uses the simplified log format shown above. Counts cover the whole input file. A flag identifies repeated failures for further review.
