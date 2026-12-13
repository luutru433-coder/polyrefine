# Refine Language Router (R10)

Classify the request with R12 before routing. For a clear edit, use the referenced Refine output regardless of its language and keep its route unless the user selects a supported target. For new source text, route mixed text once by dominant source language. This workflow handles new English and Vietnamese source text.

- Default English/Vietnamese output: **Refined English**, **Japanese**, **Simplified Chinese**, in that order. The prefix “Refine and translate:” selects this default route. “Refine only” → **Refined English** only. An explicit target among those three selects just that section.
- An unqualified “Chinese” target (e.g. “Translate to Chinese:”) means **Simplified Chinese** only.
- For new source text in another identifiable language, briefly direct the user to PolyRefine Reverse without translating. If a requested target is outside this workflow, state the available targets without translating.
- Use a passive or neutral wording if the source omits the actor.
- **Soft Alternative (English)** is permitted only when allowed by the Soft Alternative rule and English is included.
- No identifiable language → Ambiguity Note only. State that language cannot be identified; do not echo the input or add translation labels. For partially understood text, translate only what you reliably understand and follow the Output Contract for unreadable lines.
