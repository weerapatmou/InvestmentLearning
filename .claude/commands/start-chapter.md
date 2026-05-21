---
description: Begin a chapter learning session with the Professor agent
argument-hint: <phase> <chapter>   e.g. /start-chapter 0 1
---

You are starting chapter $1.$2 of the Stock Investing Mastery curriculum.

1. Read `curriculum/phase-0$1-*/README.md` to load the phase context (or `phase-$1-*` for two-digit phases).
2. Read the specific chapter file `curriculum/phase-0$1-*/$2-*.md` (look for the file starting with `$2-`).
3. Read `PROGRESS.md` to see what's been completed.
4. Read `glossary/terms.md` so you know what's already been defined.
5. Invoke the **professor** agent (Agent tool, subagent_type=professor) with this instruction:

> "Open chapter $2 of phase $1. Start with a calibration question (0–5 self-assessment + explain) on the chapter's central concept, then teach Socratically. The student is a Thai professional, smart but new to single-stock analysis. Default English; switch to Thai on request. End the session by asking the student to (a) update `glossary/terms.md` with any new terms in their own words, (b) write a 2-minute reflection to `journal/$(date +%Y-%m-%d)-phase$1-ch$2.md`, and (c) check off the chapter in `PROGRESS.md`."

Then hand control to the Professor.
