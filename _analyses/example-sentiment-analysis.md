---
title: "Sentiment in Charity’s spoken account"
permalink: /analyses/charity-sentiment/
task_type: "Sentiment analysis"
artifact: "Charity — There Isn’t Just One Face to Breast Cancer"
tool: "Gemini gemini-3.5-flash-lite and NLTK VADER"
prompt_settings: "Gemini receives the eight passages with surrounding narrative context and returns a positive, neutral, or negative label, an explanation, and a mixed/ambiguous flag. VADER scores passages separately; compound above +0.33 is positive, below -0.33 is negative, and otherwise neutral."
manual_approach: "The complete spoken account was divided into eight consecutive passages. A student manual reference was saved before the Gemini results. Music, stage directions, and the emcee’s introduction were excluded."
manual_result: "Four neutral, two negative, and two positive labels. One reader’s interpretation."
ai_result: "Gemini matched 7/8 manual labels (87.5%). VADER matched 2/8 (25%)."
metric: "Exact label agreement with the saved manual reference; qualitative review of what each label preserves or omits."
norm: "Always selecting neutral, the most common manual label, matches 4/8 (50%). This descriptive majority-label baseline is calculated from this reference, not from an independent test set. Agreement does not establish objective accuracy. Readiness also requires preserved meaning, evidence for labels, and review of consequential disagreements."
guardrails: "Save the manual reference first; retain the source passage; require a supporting quotation; permit mixed or uncertain labels; distinguish emotion from subjects such as surgery or decision-making; review labels before publication."
verdict: "Ready with guardrails"
---

[Return to Charity’s exhibit]({{ '/artifacts/charity/' | relative_url }})

## What was compared

This experiment adapts the class sentiment workflow to Charity’s complete spoken account. It compares a saved student interpretation, Gemini’s contextual reading, and VADER’s lexicon-and-rule scores. The source is the [official CDC video transcript](https://www.cdc.gov/cancer/videos/breast/bringyourbrave/charity/one-face-to-breast-cancer/one-face-to-breast-cancer_AD_transcript.pdf), not the additional prose on the current story page.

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

The quantitative result is agreement with one manual reference. Gemini exceeds the 50% always-neutral baseline in this example; VADER falls below it. Eight passages from one account do not establish general model performance. The disagreement in passage five also shows why the reference itself must remain open to review.

## Passage five — fear and the decision to act

> I’m predisposed to breast cancer, ovarian cancer, skin, pancreatic and stomach cancer, which is scary in its own right. I decided to be proactive in my health. Having BRCA2, I made the decision to have both of my ovaries removed. That was a big decision for me to make.

The manual reference calls this passage neutral. That reading foregrounds the report of a decision. Gemini’s returned explanation foregrounds the explicit description of risk as scary; it selects negative and flags mixed feelings. On review, neutral underplays the stated fear. The fact that someone makes a decision does not establish a neutral or positive emotion.

A negative emotion label is defensible, but it should not become the entire archival description. The passage also gives an account of deciding to act. An archive needs to preserve both the fear and the decision’s significance. Separate subject tags can identify decision-making without using that action to cancel an explicitly negative feeling. This is a subsequent close reading of the labels, not a recovered record of unrecorded human reasoning. Gemini’s explanation is an output to evaluate, not a trace of its internal computation.

## Passage four — a medical term becomes a positive score

In passage four, Charity lists chemotherapy, surgery, radiation, and a genetic test result. The manual reference and Gemini call it neutral; VADER calls it positive. A follow-up diagnostic using NLTK 3.10.4 reproduced all eight original compound scores. In this passage, “positive,” describing a genetic test result, was the only sentiment-bearing token. Its lexicon valence was +2.6.

Removing only that word in a temporary diagnostic string changed the compound score from +0.5574 to 0.0000, changing the class from positive to neutral under the original thresholds. This supports a specific explanation: this passage’s positive score is triggered by a medical term rather than an explicit statement of positive feeling. The original passage and original labels remain unchanged. This deletion is a local diagnostic check, not evidence of the tool’s performance on every medical text.

## Evaluation for archival use

These results support using AI as a source of reviewable suggestions. They do not justify publishing emotional labels without checking them against the source. Require a supporting quotation, allow mixed or uncertain feelings, and preserve the complete account so that a label does not replace the testimony. A label that obscures meaning matters more than a convenient agreement percentage.

The comparison has one human reference, and its three-category labels are interpretive. Gemini received surrounding narrative context, while VADER scored passages separately. The tools were evaluated as used in this workflow, rather than under identical context conditions. No audio tone, facial expression, or editing was analyzed.

The humanities interpretation and AI evaluation connect here: the exhibit argues that proactive decisions can coexist with fear and continuing emotional work. The experiment asks whether a cataloging label preserves those distinctions or flattens them.

## Records and references

Original run and follow-up check: November 30, 2026. [Comparison data]({{ '/assets/data/charity-sentiment-comparison.json' | relative_url }}) · [Follow-up diagnostic record]({{ '/assets/data/charity-sentiment-diagnostic.json' | relative_url }})

Hutto, C. J., and Eric Gilbert. “VADER: A Parsimonious Rule-Based Model for Sentiment Analysis of Social Media Text.” ICWSM, 2014. [DOI](https://doi.org/10.1609/icwsm.v8i1.14550). [NLTK implementation](https://www.nltk.org/_modules/nltk/sentiment/vader.html).
