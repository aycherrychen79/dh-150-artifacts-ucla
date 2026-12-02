---
title: "Sentiment in Charity’s spoken account"
permalink: /analyses/charity-sentiment/
task_type: "Sentiment analysis"
artifact: "Charity — There Isn’t Just One Face to Breast Cancer"
tool: "Gemini (gemini-3.5-flash-lite) and VADER, through NLTK"
prompt_settings: "Gemini read the eight passages together and supplied an emotion label, an explanation, and a flag for mixed or unclear feelings. VADER scored each passage separately using a word list and rules. Scores above +0.33 were labeled positive, below -0.33 negative, and the rest neutral."
manual_approach: "I divided Charity’s complete spoken account into eight consecutive passages and saved the manual labels before seeing Gemini’s results. I left out music, stage directions, and the emcee’s introduction."
manual_result: "Four neutral, two negative, and two positive labels. These are one reader’s judgments."
ai_result: "Gemini matched 7/8 manual labels (87.5%). VADER matched 2/8 (25%)."
metric: "How often each tool matched the manual label, followed by a closer reading of the disagreements."
norm: "Labeling every passage neutral would match 4/8 manual labels (50%). This gives a simple baseline for these eight passages, not an independent test of either tool. A match with my reading does not necessarily mean a label is correct."
guardrails: "Keep each passage beside its label, ask for supporting words from the source, allow mixed or uncertain feelings, and check the labels before adding them to the archive. Save the manual reading before seeing the AI results."
verdict: "Useful for suggestions, with human review"
---

[Return to Charity’s exhibit]({{ '/artifacts/charity/' | relative_url }})

## What was compared

I used the class sentiment workflow to compare three readings of Charity’s complete spoken account: the saved manual labels, Gemini’s labels, and VADER’s scores. VADER uses a list of words with assigned emotional values, along with rules for combining them. The text came from the [official CDC video transcript](https://www.cdc.gov/cancer/videos/breast/bringyourbrave/charity/one-face-to-breast-cancer/one-face-to-breast-cancer_AD_transcript.pdf). The extra written material on her current webpage was not part of this experiment.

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

Gemini matched seven of the eight manual labels, while VADER matched two. Simply choosing neutral every time would match four. Gemini did better than that baseline here, but eight passages from one story cannot tell us how well it will do on other stories. We also need to check whether the manual labels make sense. Passage five is a good example.

## Passage five — fear and the decision to act

> I’m predisposed to breast cancer, ovarian cancer, skin, pancreatic and stomach cancer, which is scary in its own right. I decided to be proactive in my health. Having BRCA2, I made the decision to have both of my ovaries removed. That was a big decision for me to make.

The saved manual label is neutral. This reading puts the emphasis on Charity explaining what she decided to do. Gemini instead points to her description of the risk as scary, labels the passage negative, and flags mixed feelings. Looking back at the passage, I think neutral gives too little weight to the fear she directly names. Making a decision does not mean that she feels neutral about it.

That makes Gemini’s negative label reasonable. Still, it leaves out part of what we would want a visitor to understand: Charity is frightened and is also explaining her decision to act. A catalog entry could use an emotion label alongside a separate tag for decision-making, with the passage available to read. My explanation here is a later reading of the saved results; the original record does not tell us every reason behind the manual choice. Likewise, Gemini’s explanation tells us what it reported, not how its internal computation worked.

## Passage four — what does “positive” mean here?

In passage four, Charity lists chemotherapy, surgery, radiation, and a genetic test result. The manual label and Gemini’s label are neutral, but VADER calls it positive. I checked this result using NLTK 3.10.4 and reproduced all eight original compound scores. In passage four, the only word carrying a sentiment value was “positive,” which refers to the test result. VADER’s word list assigns it a value of +2.6.

To test its effect, I removed only that word from a temporary copy of the passage. The compound score fell from +0.5574 to 0.0000, changing the label from positive to neutral under the same thresholds. So we can explain this particular result: VADER treats the medical use of “positive” as a sign of positive feeling. This check does not show that it fails on every medical text. The original passage, scores, and labels are all kept in the linked records.

## Evaluation for archival use

For this archive, I would use AI to suggest labels for review. Gemini’s disagreement helped me reconsider the neutral label, and the VADER check exposed a problem with a medical term. Both were useful findings. Before publishing a label, I would ask which words support it, whether the passage contains mixed feelings, and what the label leaves out. Visitors should still be able to read the account themselves.

There are limits to this comparison. It uses one human reading and only three emotion categories. Gemini saw the surrounding narrative, while VADER scored each passage separately, so this was not a test under identical conditions. It also analyzed text rather than Charity’s voice, facial expressions, or the video’s editing.

This matters for the larger project because Charity’s story shows that taking action can involve fear and loss as well as confidence. If the archive reduces her account to one emotional label, it can lose the very details that make the story worth reading.

## Records and references

Original run and follow-up check: November 30, 2026. [Comparison data]({{ '/assets/data/charity-sentiment-comparison.json' | relative_url }}) · [Follow-up diagnostic record]({{ '/assets/data/charity-sentiment-diagnostic.json' | relative_url }})

Hutto, C. J., and Eric Gilbert. “VADER: A Parsimonious Rule-Based Model for Sentiment Analysis of Social Media Text.” ICWSM, 2014. [DOI](https://doi.org/10.1609/icwsm.v8i1.14550). [NLTK implementation](https://www.nltk.org/_modules/nltk/sentiment/vader.html).
