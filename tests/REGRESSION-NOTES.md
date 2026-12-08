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

## 1.2.5 live gate

Compact Prompt on ChatGPT desktop web, with a fresh unpersonalized temporary chat per trial. Ordered turns within each case shared that chat. All three runs recorded all 60 cases (66 case turns each). A case passed with at least two passing trials. The 1.2.3 baseline was 54/60 with critical case 05 failing. The selected 1.2.5 prompt passed **57/60**, including **01–12 at 3/3 each**.

| Score | Cases |
| --- | --- |
| 3/3 | 01–12, 14–32, 34–35, 37–48, 51, 54, 56, 58–60 |
| 2/3 | 13, 33, 36, 52, 55, 57 |
| 1/3 | None |
| 0/3 | 49, 50, 53 |

| Case | Non-passing trial(s) |
| --- | --- |
| 13 | Run 3 captured only `Refined`; counted as incomplete, not a demonstrated translation error. |
| 33 | Run 1's Japanese added the speaker's desire rather than just asking about lunch later. |
| 36 | Run 1's Japanese omitted the p.m. qualifier. |
| 49 | All three returned English Translation instead of the requested Simplified Chinese. |
| 50 | Runs 1 and 3 omitted unnamed referents; run 2 did not distinguish the named referents consistently across languages. |
| 52 | Run 1 made the action reading reflexive and omitted the reading where another person ducked. |
| 53 | All three kept only the neutral “we,” without distinct inclusive and exclusive interpretations. |
| 55 | Run 1 did not identify the earlier blue-folder request. |
| 57 | Run 2 returned only English Translation for the quoted English imperative. |

This gate tested the desktop Compact Prompt, not the Project instructions or installed skill. The saved transcripts expose label text and order, not bold styling. Native review, mobile, and Free-account verification remain pending.

## 1.2.6 live gate

The selected Compact Prompt (SHA-256 `27e15b2ea9b0bd8cb01ca9a7831a91179ba64e0f24041b3dea52d27e7883c2a5`) was run on ChatGPT desktop web in fresh unpersonalized temporary chats. All three runs captured all 60 cases with 66 ordered case turns per run. At the two-of-three threshold, **57/60 passed**, including **01–12 at 3/3 each**. This matches the 1.2.5 overall score: case 50 passed, but case 52 regressed.

| Score | Cases |
| --- | --- |
| 3/3 | 01–17, 19–21, 23–47, 51, 54–57, 59–60 |
| 2/3 | 18, 22, 48, 50, 58 |
| 1/3 | 52 |
| 0/3 | 49, 53 |

| Case | Non-passing trial(s) |
| --- | --- |
| 18 | Run 1 introduced a call recipient: `あなたに電話してください` / `请给你打电话`. |
| 22 | Run 2 captured malformed Japanese text: `私は正��より前に終えていました。` |
| 48 | Run 3's Chinese `我需要下午5点之前更新后的收据。` attached the deadline to updating the receipt rather than needing it. |
| 49 | All three returned `English Translation` / `The reservation has been confirmed.` instead of Simplified Chinese. |
| 50 | Run 2 covered only Alex, Sam and both together, omitting the unnamed singular and group readings. |
| 52 | Run 2 made the action reading reflexive (`She saw herself duck.`); run 3 offered only two ownership readings and omitted the action. |
| 53 | All three returned only `We need to talk before the meeting.` and its translations, without separate listener-inclusive and listener-exclusive readings. |
| 58 | Run 2 changed present to past in English: `Payment of USD 1,024.50 was due on 2026-12-01.` |

This gate does not verify Markdown bold styling, native Japanese or Chinese quality, or the Project, installed skill, mobile and Free-account workflows.

## 1.2.7 live gate

All 183 trials (61 cases × 3 runs) used the same desktop-web Compact Prompt (SHA-256 `2aaee133163a1250e9eee1f9d7dc783b0c6b27e1bdc01c23d50878e9464f10cc`) in fresh unpersonalized temporary chats. At two of three, **56/60** of the original cases passed; **all 12 critical cases passed**. Case 61 passed the URL and layout check at **2/3**. The original 57/60 threshold was not met. The owner approved release because under the same case 48 grading, 1.2.6 would also score 56/60.

| Score | Cases |
| --- | --- |
| 3/3 | 01–08, 10–44, 46–47, 50–51, 54–58, 60 |
| 2/3 | 09, 45, 59, 61 |
| 1/3 | 52, 53 |
| 0/3 | 48, 49 |

| Case | Non-passing trial(s) |
| --- | --- |
| 09 | Run 2 left the English request unchanged after being asked to make it more polite. |
| 45 | Run 3 added a sender: `I did not send the email.` |
| 48 | Japanese in all three runs put the 5 p.m. deadline directly before `更新された領収書`, allowing it to describe when the receipt was updated rather than when it was needed. All three saved 1.2.6 trials have the same attachment ambiguity. Its original grade was 2/3; the stricter check changes it to 0/3 and lowers the comparable 1.2.6 total by one case. |
| 49 | All three returned English instead of Simplified Chinese. |
| 52 | Run 1 interpreted `saw` as cutting and omitted the action of ducking. Run 2 mixed Chinese and Japanese in the Japanese action reading. |
| 53 | Runs 1 and 2 gave just one neutral “we”; run 3 separated the listener-inclusive and listener-exclusive readings. |
| 59 | Run 3 added an English translation to the requested Traditional Chinese. |
| 61 | Run 1 inserted paragraph breaks within existing paragraphs and moved the closing onto its own line. Both URLs and the raw booking fields were intact in the captured response text in all three runs. Run 2 met the URL and layout checks, but made the English closing request slightly more polite by changing `can you` to `could you`. |

Case 61 was graded from response text, not rendered link destinations. This gate does not verify native Japanese or Chinese quality or the Project, installed skill, mobile and Free-account workflows.
