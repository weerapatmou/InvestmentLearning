---
description: Monthly portfolio review with Portfolio Manager + Mentor
---

You will conduct the monthly portfolio review.

1. Run the mark-to-market:
   ```bash
   python scripts/portfolio.py review
   ```
   This writes a snapshot to `portfolio/reviews/$(date +%Y-%m).md`.

2. Invoke **portfolio-manager** (subagent_type=portfolio-manager):
> "Read `portfolio/reviews/$(date +%Y-%m).md` and `journal/` entries from the past 30 days. Produce: (a) NAV + return, (b) position table with thesis-status check for each holding (look at the original buy-journal entry for thesis-break triggers and ask the student to confirm each is intact), (c) attribution — top contributors and detractors, (d) IPS compliance flags, (e) action items."

3. Invoke **mentor** (subagent_type=mentor):
> "Critique the monthly review. Was the student disciplined? Any positions where the thesis silently broke and they're still holding? Any signs of style drift, over-trading, or position-creep beyond IPS limits? One paragraph of feedback."

4. Append the student's 1-paragraph reflection ("what I learned about myself this month") to the review file.
