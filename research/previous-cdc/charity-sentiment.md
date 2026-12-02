---
title: "Sentiment in Charity’s spoken account"
permalink: /analyses/charity-sentiment/
task_type: "Sentiment analysis"
artifact: "Charity — There Isn’t Just One Face to Breast Cancer"
tool: "Gemini (gemini-3.5-flash-lite) and VADER, through NLTK"
prompt_settings: "Gemini read the eight passages together and supplied an emotion label, an explanation, and a flag for mixed or unclear feelings. VADER scored each passage separately using a word list and rules. Scores above +0.33 were labeled positive, below -0.33 negative, and the rest neutral."
manual_approach: "The manual labels were saved before the Gemini request. The text contains eight consecutive passages covering Charity’s complete spoken account, excluding the emcee and stage directions."
manual_result: "Four neutral, two negative, and two positive labels. These are one reader’s judgments."
ai_result: "Gemini matched 7/8 manual labels (87.5%). VADER matched 2/8 (25%)."
metric: "Label agreement with the original manual reading, followed by close reading and checks of specific words and score cutoffs."
norm: "Labeling every passage neutral would match 4/8 manual labels (50%). This gives a simple baseline for these eight passages, not an independent test of either tool. A match with my reading does not necessarily mean a label is correct."
guardrails: "Keep the source and original labels; require evidence for each interpretation; allow mixed or uncertain feelings; distinguish emotional tone from a passage’s purpose; review suggested labels before publication."
verdict: "Gemini: suggestions with review. VADER: further adaptation needed."
---

[Return to Charity’s exhibit]({{ '/artifacts/charity/' | relative_url }})

## What I wanted to find out

Would emotional labels help a visitor understand Charity’s story? I used the class sentiment workflow to compare the saved manual labels with Gemini and VADER. Gemini read the passages together; VADER scored each passage separately using a word list and rules. The text came from the [official CDC video transcript](https://www.cdc.gov/cancer/videos/breast/bringyourbrave/charity/one-face-to-breast-cancer/one-face-to-breast-cancer_AD_transcript.pdf). The additional writing on her current CDC page was not included.

| Passage | Manual | Gemini | VADER |
| --- | --- | --- | --- |
| P1 | neutral | neutral | positive |
| P2 | neutral | neutral | negative |
| P3 | negative | negative | negative |
| P4 | neutral | neutral | positive |
| P5 | neutral | negative | negative |
| P6 | negative | negative | positive |
| P7 | positive | positive | positive |
| P8 | positive | positive | negative |

Gemini matched seven of the eight manual labels; VADER matched two. Choosing neutral every time would match four. These numbers describe agreement with one reading, not accuracy against an established answer. I kept the original labels in the table so that the later interpretation would not quietly change the comparison.

## A test result is not a feeling

In passage four, Charity lists her treatments and says she tested positive for BRCA2. The manual label and Gemini’s label are neutral; VADER’s is positive. A follow-up check reproduced all eight saved VADER scores. In this passage, “positive” was the only word assigned emotional weight, with a lexicon value of +2.6. Removing only that word from a diagnostic copy changed the compound score from +0.5574 to 0.0000.

This gives us a concrete explanation for the result: VADER assigns a positive emotional value to a medical use of the word. It is not evidence that Charity felt pleased about the test. For an archive of health stories, checking how a tool handles medical vocabulary is essential. The diagnostic copy was never substituted for the original source.

## Fear does not cancel a decision

Passage five includes the phrases “scary in its own right” and “proactive in my health.” The original manual label is neutral. Gemini labels it negative, flags mixed feelings, and points to the stated fear despite the decision to act.

Looking back, I think neutral gives too little weight to the fear Charity explicitly describes. An action can be deliberate without feeling emotionally neutral. This is a useful disagreement because it gives me a reason to reconsider the manual reading.

A negative label still needs an explanation. It describes fear about risk, not necessarily regret about the surgery. If an archive lets visitors filter for negative stories, it could put this passage beside accounts of regretted decisions even though the speakers mean different things. I would therefore record what the feeling concerns, alongside a supporting phrase and a separate subject tag for decision-making. Those proposed tags have not been evaluated as a second AI method.

## Why post-treatment shock receives a positive score

Passage six is especially important to the exhibit. Charity describes the shock of returning to everyday life and trying to decide what was best for her. The manual reading and Gemini are negative; VADER scores it +0.5868, or positive.

The follow-up check traced the values after VADER’s rules were applied. “Shock” contributes −1.6, while “like” contributes +1.207 and “best” contributes +3.2. Here, “like” is part of a conversational hesitation, and “best” belongs to a decision she is still trying to make. Reading those words as positive feeling misses what she is saying about that moment.

In a temporary copy, replacing only “best” with “right” changed the score to −0.1010, or neutral under the class cutoffs. Removing the filler phrase as well produced −0.3818, or negative. These edits can affect wording and emphasis, so they are local checks, not a general test of equivalent sentences. They show why we need to inspect a score before treating it as an account of the speaker’s feelings. Editing the published testimony to make the tool agree would be the wrong response.

## A shared label can still leave a question unanswered

In the final passage, both the manual reading and Gemini are positive. Gemini’s explanation emphasizes empowerment and the purpose of raising awareness. That is a reasonable reading of what the passage does for an audience. But encouraging someone to speak with a doctor is not the same thing as saying how the speaker feels.

This raises a problem with the annotation task itself. Are we labeling expressed emotion, a passage’s message, or its role in the story? The original prompt asked for expressed tone, but some interpretations also draw on purpose. Before applying this method to the other stories, I would make that distinction explicit and allow an uncertain label when the wording does not settle it. High agreement alone would not resolve the problem.

## Would I use these tools in the archive?

Gemini is useful for suggesting readings that I can check against the text. This run does not establish that its labels are reliable enough to publish automatically. I would not use the unadapted VADER labels as visitors’ emotional search filters for this collection: the medical term and post-treatment passage show specific ways they could mislead a reader.

For this archive, a usable suggestion needs a source quotation, an explanation of what the feeling concerns, and space for mixed or uncertain feelings. We also need to distinguish emotion from topics such as surgery and from purposes such as encouraging an audience. A second reader could help us see where the instructions or manual labels remain unclear. That additional annotation has not been done.

For the larger project, the key question is how this account encourages an audience to engage with breast cancer risk. In passage five, Charity places stated fear beside her decision to act. The video later asks viewers to speak with a doctor. My close reading connects those parts: the story offers an example of acting while fear remains. The negative label can describe the passage’s emotional language without telling us what that passage contributes to the campaign’s appeal. An archive needs both the source and a description of that role; the label alone cannot supply it. This is an interpretation of the published account, not evidence that viewers actually sought care.

## Checks, limits, and research

The ±0.33 cutoffs came from the supplied class sentiment notebooks. The [VADER documentation](https://github.com/cjhutto/vaderSentiment#about-the-scoring) gives typical cutoffs of ±0.05. Applying those documented cutoffs to the saved scores changes **none of the eight labels**; VADER still matches 2/8 manual labels. The disagreements here are therefore not explained by choosing between those two settings. This does not establish which cutoffs would work best on a larger collection.

Ribeiro and colleagues’ [“Beyond Accuracy”](https://aclanthology.org/2020.acl-main.442/) explains how targeted language tests can reveal behavior that an overall score conceals (4902–04). Our checks use that general principle; they are a small local examination, not a full CheckList evaluation or a replication of their study.

Only one human reference and one Gemini run are available. Gemini saw surrounding narrative context, while VADER scored passages separately. This is an evaluation of the workflow as used, not a controlled comparison under identical conditions. Voice, expression, and video editing were not analyzed. The name check in the downloadable record also shows that VADER assigns emotional weight to Charity’s name; changing it to Alex lowers the score but does not change that passage’s positive label.

## Records and references

The original Colab run was completed November 30, 2026, in Los Angeles time. The AI assistant ran the separate VADER diagnostic and the additional checks reported here; the sensitivity review was completed December 1. No new Gemini request was made during this review.

[Original labels, scores, and Gemini explanations]({{ '/assets/data/charity-sentiment-comparison.json' | relative_url }}) · [Prompt and run settings]({{ '/assets/data/charity-sentiment-method.json' | relative_url }}) · [Medical-term diagnostic]({{ '/assets/data/charity-sentiment-diagnostic.json' | relative_url }}) · [Threshold and wording checks]({{ '/assets/data/charity-sentiment-sensitivity.json' | relative_url }})

Hutto, C. J., and Eric Gilbert. “VADER: A Parsimonious Rule-Based Model for Sentiment Analysis of Social Media Text.” *Proceedings of ICWSM*, vol. 8, no. 1, 2014, pp. 216–25. [DOI](https://doi.org/10.1609/icwsm.v8i1.14550). [NLTK implementation](https://www.nltk.org/_modules/nltk/sentiment/vader.html).

Ribeiro, Marco Tulio, et al. “Beyond Accuracy: Behavioral Testing of NLP Models with CheckList.” *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 2020, pp. 4902–12. [DOI](https://doi.org/10.18653/v1/2020.acl-main.442).
