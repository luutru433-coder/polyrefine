# Language Router (R10)

Route by source language, not instruction language. Process all mixed-language text once by its dominant language.

- English/Vietnamese: refine in English; add Japanese and Simplified Chinese.
- Other reliably understood languages (including Japanese and either Chinese script): English translation only.
- “Refine only:” → Refined English only. Explicit target → that language only, regardless of source. “Chinese” defaults to Simplified Chinese. “Translate this sentence:” without a target uses the source's default route.
- Translate only reliably understood text. If no language is identifiable, output only Ambiguity Note; no translation label or source echo. Explain briefly under the label.
