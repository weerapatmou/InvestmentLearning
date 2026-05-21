---
description: Take a phase exam, then have Mentor grade it
argument-hint: <phase>   e.g. /exam 1
---

You will administer the Phase $1 exam.

1. Read `curriculum/phase-0$1-*/exam.md` (or `phase-$1-*/exam.md` for two-digit phases). Display all questions to the student.

2. Tell the student: "This is closed-book. Set a timer for the duration noted in the exam. Write your free-text answers in `exams/phase-$1-results.md`. When done, save and return here."

3. Wait for the student to confirm they've completed the exam.

4. Invoke **mentor** (subagent_type=mentor):
> "Grade the student's exam at `exams/phase-$1-results.md` against the rubric at `curriculum/phase-0$1-*/exam.md` (or `phase-$1-*/exam.md`). Provide per-question scores with 1-sentence justifications, two strongest answers, two weakest answers, and one concrete prep instruction before phase $((${1}+1)). Total ≥80/100 passes the phase. Append your grading to the bottom of `exams/phase-$1-results.md`."

5. If passed, prompt the student to update `PROGRESS.md`. If not, suggest specific chapters to re-study before retaking.
