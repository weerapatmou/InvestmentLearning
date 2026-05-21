---
description: Walk through a company's most recent 10-K with the Filing Reader
argument-hint: <TICKER>   e.g. /dissect-10k AAPL
---

You will help the student dissect the most recent 10-K filed by **$1**.

1. Ensure a `research/$1/` folder exists (create if not).
2. Invoke the **filing-reader** agent (Agent tool, subagent_type=filing-reader) with this instruction:

> "Locate the most recent 10-K for ticker $1 on SEC EDGAR (https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=$1&type=10-K). Cite the accession number, filing date, and URL. Then walk the student through a full section-by-section dissection: Item 1, 1A, 7, 7A, 8 (with deep coverage of revenue recognition, segments, debt schedule, leases, related-party, and any unusual footnotes), 9A. Write the dissection memo to `research/$1/filings-notes-<accession>.md`. Cite every claim by item number and page. Pause for student input at each major section so they can ask questions and form their own view before you reveal yours."

3. After the dissection, suggest the student invoke **red-flag-detector** with `/build-thesis $1` for the next step, or `subagent_type=red-flag-detector` directly to run accounting-quality scan over the same filing.
