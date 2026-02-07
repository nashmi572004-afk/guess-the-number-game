# self_learn.py

## Purpose

This Python script (`self_learn.py`) enables the agent to perform self-analysis of its recent session transcripts. It identifies patterns of successful and failed tool calls, prolonged troubleshooting, and areas of inefficiency in the agent's operations.

Based on this analysis, the script extracts actionable lessons and insights. These lessons are then appended to `memory/lessons_learned.md`, providing a continuously updated knowledge base for self-improvement.

## Usage

The script is designed to be executed periodically, ideally via a scheduled task (e.g., a cron job).

When run, it performs the following steps:
1.  **Locates Transcripts:** It looks for recent daily memory files (e.g., `YYYY-MM-DD.md`) within the `memory/` directory.
2.  **Analyzes Content:** It parses the content of these transcripts to:
    *   Count successful and failed tool calls.
    *   Identify indicators of troubleshooting (e.g., retries, error messages).
    *   Detect signs of inefficiency (e.g., lengthy operations, redundant steps).
3.  **Extracts Lessons:** It synthesizes the analysis into actionable lessons.
4.  **Appends Lessons:** It appends the newly generated lessons to `memory/lessons_learned.md`. If `memory/` or `memory/lessons_learned.md` do not exist, they will be created.

## Scheduling

This script is intended to be run daily via a cron job (or similar task scheduler). For example, to run daily at 08:00 UTC (10:00 AM Amman time), the cron entry would be:

`0 8 * * * /usr/bin/env python3 /path/to/your/workspace/self_learn.py`

(Note: The exact path to python and the script may vary depending on the environment.)
