# Changelog

## 1.2.6

- Clarify that explicit target languages override default routing and allow passive or neutral wording when the source omits the actor.
- Require separate supported named and unnamed pronoun readings, including listener-inclusive and listener-exclusive readings of unresolved “we” in direct proposals and obligations.
- Add a [Vietnamese usage guide](docs/USAGE.vi.md) for the Portable Pack and ChatGPT Projects.
- The [three-run Compact Prompt gate](tests/REGRESSION-NOTES.md#126-live-gate) matched 1.2.5 at 57/60, with all 12 critical cases at 3/3. Case 50 now passes; 49, 52 and 53 remain below the threshold.

## 1.2.5

- Show both Vietnamese pronoun readings with complete language labels, route identifiable non-English/non-Vietnamese sources to English by default, and flag unidentifiable language without echoing the input.
- Check named and unnamed pronoun referents; preserve reported futures and avoid shifting tense based on the current date.
- In the [three-run Compact Prompt gate](tests/REGRESSION-NOTES.md#125-live-gate), 57/60 cases and all 12 critical cases met the two-of-three bar. Cases 49, 50 and 53 remain unresolved; native review and other entry points have not been verified.

## 1.2.3

- Preserve modals, explicit pronouns, exclusive deadlines, currency codes and date spellings; complete English sentences without inventing an actor.
- Separate materially different readings and keep ambiguity labels on their own lines. Omit tone alternatives that add obligations or expectations or change completed acts into decisions.
- Record the [1.2.2 live results](tests/REGRESSION-NOTES.md#122-live-run) and add smoke checks for the reported regressions.

## 1.2.2

- Preserve specific accusations in translations and in any Soft Alternative. Add a scamming example that uses 诈骗 and omits the weaker alternative.
- Record the 1.2.1 retest results for cases 08–12; live 1.2.2 retesting and native review are pending.

## 1.2.1

- Treat post-setup messages as translation source, not chat or commands to act; keep explicit rewrite and language routing.
- Preserve explicit Japanese and Chinese pronouns, aspect, tense, modal choice, directive strength and bare identifiers.
- Require both supported directions for unresolved Vietnamese kinship pronouns and add four short examples to the generated prompts.
- Record the [1.2.0 live regressions](tests/REGRESSION-NOTES.md); live 1.2.1 retesting and native review are pending.

## 1.2.0

- Initial repository release candidate: R01–R13, including Semantic Lock, context isolation, intent-based revisions, routing and fixed output sections.
- One rule source builds the portable prompts and a skills-only plugin submission ZIP.
- Added 60 acceptance cases and offline packaging checks.
- ChatGPT Free compatibility and Directory approval are not verified. See the acceptance criteria for live checks and native Japanese/Chinese review.
