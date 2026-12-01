# Portable Pack regressions from 1.2.0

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

Cases 06, 07, 09 and 12 passed in 1.2.0 and should be rerun unchanged. Cases 13–60, ChatGPT Free, and a physical mobile device were not tested in this run. The 1.2.1 prompts have not been rerun live; Japanese and Chinese candidates still need native review.
