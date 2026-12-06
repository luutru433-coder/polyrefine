# Portable Pack regression notes

## 1.2.0 run

Lưu reported a 12-case run on December 1, 2026 (GPT-5.6 Luna, Medium, paid ChatGPT Work, Windows web). Each case started in a separate chat with the Compact Prompt sent before the input. Cases 08 and 09 used two separate input turns. The setup acknowledgements were not scored.

| Case | Observed in 1.2.0 | Check in 1.2.1 |
| --- | --- | --- |
| 01 | Conversational reply instead of the three translation sections. | Check one short setup acknowledgement, then all three labeled sections for the input. |
| 02 | Japanese turned ongoing scamming into trying to scam. | Check ongoing aspect and assertion in every language. |
| 03 | Japanese used 相手 and wording compatible with “not yet.” | Check explicit plural they and simple-past negation. |
| 04 | English changed might to may; Japanese omitted we. | Check the original modal and explicit pronouns. |
| 05 | Only one kinship-pronoun reading, without the requested sections or note. | Check both speaker/addressee directions, three languages each, and a final Ambiguity Note. |
| 08 | Context stayed isolated, but Japanese dropped I and both target languages dropped it. | Check both turns for explicit pronouns, and no carry-over of Room 301 to the second turn. |
| 10 | English weakened told to asked; Japanese used ほしい. | Check directive strength and that the reported instruction is translated as data. |
| 11 | Both IDs survived, but all three outputs inserted an inferred type for H2T-301. | Check exact IDs and bare H2T-301 in every output. |

Cases 06, 07, 09 and 12 passed in 1.2.0. Cases 13–60, ChatGPT Free, and a physical mobile device were not tested in that run.

## 1.2.1 retest

| Case | Result | Observation |
| --- | --- | --- |
| 08 | Pass | Turn one kept the manager and Room 301; turn two kept it / それ / 它 and tomorrow. |
| 09 | Pass | The room-check request became more polite in all three languages without importing Room 301. |
| 10 | Pass | The instructions to rewrite the email kept the correct speaker and actor. |
| 11 | Pass | Both IDs remained exact in all languages; only AB-00421 was labeled a reservation. |
| 12 | Fail | English and Japanese kept the main accusation. Chinese used generic 欺骗 instead of a specific scam term; Soft Alternative weakened scamming to deceiving. |

In 1.2.2, the rules preserve the specific scam accusation in every language and omit any Soft Alternative that would weaken it.

## 1.2.2 live run

Compact Prompt on ChatGPT desktop web, with unpersonalized temporary chats per case: **01–12: 12/12 pass; 13–60: 36/48 pass**. The 12 failures to retest in 1.2.3:

| Case | Observed failure |
| --- | --- |
| 32 | Changed Can to Could and dropped explicit “you” in Japanese. |
| 36 | Japanese used an inclusive rather than exclusive 3 p.m. deadline. |
| 38 | Soft Alternative added a necessity to express disagreement. |
| 41 | Soft Alternative introduced an expectation and blurred non-delivery. |
| 45 | Returned a subjectless English fragment. |
| 48 | Japanese used an inclusive rather than exclusive 5 p.m. deadline. |
| 50 | Combined possible referents instead of giving distinct full interpretations. |
| 52 | Assumed who “her” referred to and put the note inline with its label. |
| 53 | Did not distinguish inclusive and exclusive “we.” |
| 55 | Revised the correct request, but Japanese used an inclusive noon deadline. |
| 57 | Changed completed rejection to a decision to reject in the Soft Alternative; put the note inline with its label. |
| 58 | Localized the currency code and date in Japanese and Chinese. |

Native Japanese and Chinese review, Project and plugin runs, mobile, and Free-account verification remain separate gates.

## 1.2.3 final live run

Compact Prompt on ChatGPT desktop web, one unpersonalized temporary chat per case, on merged main (`2dc3714`): **57/60 passed**.

| Case | Observed failure |
| --- | --- |
| 17 | Japanese used 待つつもり, adding intention to the reported future. |
| 50 | Omitted the supported reading where “they” refers to an unnamed single person. |
| 54 | Labeled a copy of the source English Translation despite not identifying a language. |
