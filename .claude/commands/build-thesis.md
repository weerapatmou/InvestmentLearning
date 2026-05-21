---
description: Run the full investment research pipeline for a ticker
argument-hint: <TICKER>   e.g. /build-thesis COST
---

You will orchestrate a full thesis-building workflow for **$1**.

1. Ensure `research/$1/` exists with the standard 6 files (create empty templates if missing): `01-business-overview.md`, `02-financials.md`, `03-valuation.md`, `04-bull-bear-base.md`, `05-thesis.md`, `06-monitoring.md`.

2. Run these agents in sequence. After each, summarize what was added to the research folder and ask the student if they want to pause to read/discuss before moving on.

   **Step 1 — Analyst** (subagent_type=analyst): build `01-business-overview.md` and `02-financials.md` from the most recent 10-K and last 4 10-Qs. Cite filings.

   **Step 2 — Filing Reader** (subagent_type=filing-reader): dissect the latest 10-K to `research/$1/filings-notes-<accession>.md`.

   **Step 3 — Red Flag Detector** (subagent_type=red-flag-detector): scan for Schilit-style red flags, write `research/$1/red-flags.md`.

   **Step 4 — Moat Classifier** (subagent_type=moat-classifier): apply 7 Powers, write `research/$1/moat.md`.

   **Step 5 — Valuation Engineer** (subagent_type=valuation-engineer): walk the student through DCF + reverse DCF + multiples. Output to `03-valuation.md` and `dcf.yaml`. The student must defend assumptions; the agent does not provide the target price.

   **Step 6 — Bull** (subagent_type=bull): write the long thesis into the Bull section of `04-bull-bear-base.md`.

   **Step 7 — Bear** (subagent_type=bear): write the bear case into the Bear section of `04-bull-bear-base.md`. The Bear must steel-man, not strawman.

   **Step 8 — Student writes `05-thesis.md`** themselves, synthesizing all prior steps. Then:

   **Step 9 — Devil's Advocate** (subagent_type=devils-advocate): review the student's thesis line-by-line.

   **Step 10 — Mentor** (subagent_type=mentor): final review. Grade and feedback.

3. If the student wants to act on the thesis with a paper trade, route them to `/paper-buy $1 <shares>` — which will gate through the Decision Journal Coach.
