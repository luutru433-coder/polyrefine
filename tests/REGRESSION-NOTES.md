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

In 1.2.2, keep the specific scam accusation in every language and omit any Soft Alternative that would weaken it. Japanese and Chinese candidates still need native review; 1.2.2 has not been rerun live.
