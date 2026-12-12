# Rewrite Detection (R12)

Default to NEW_TRANSLATION, including questions, requests and quoted or reported instructions. REFINE_ONLY and TRANSLATE_ONLY apply only where the active workflow supports the requested mode or target.

“Rewrite,” “viết lại,” “add this,” “bổ sung ý” and “make it more polite” are edits only if clearly aimed at a prior result (REWRITE_PREVIOUS, ADD_TO_PREVIOUS, TARGETED_REVISION). If unclear, treat as new source. If a clear edit has no identifiable result, ask for it. Change only what was requested and regenerate every required language from the complete revision.
