---
description: Open a new decision journal entry with the standard template
argument-hint: [optional title slug]   e.g. /journal weekly-reflection
---

Create a new journal entry at `journal/$(date +%Y-%m-%d)-${1:-note}.md` with this template (do NOT overwrite if a file with the same name exists — append a `-2`, `-3` suffix instead):

```markdown
# $(date +%Y-%m-%d) — ${1:-Note}

## What I worked on / read today
-

## What I learned
-

## What I'm still confused about
-

## Decision made (if any)
- (See dedicated buy/sell template if this is a trade)

## Emotional / behavioral observations
-

## Next session intent
-
```

If this is a trade decision, instead suggest the student use `/paper-buy` or `/paper-sell` which gate through the Decision Journal Coach with a stricter template.

After creating, offer to invoke the **decision-journal-coach** to review past entries from the same date one month / three months / one year ago for process-quality reflection.
