---
title: Reading the words without losing the warning
permalink: /analyses/poster-ocr/
task_type: Transcription (OCR)
artifact: Obey cancer’s danger signals
tool: Tesseract 5.5.0
reference_heading: Reference transcription
manual_approach: A 97-word draft of the poster’s main message, prepared with AI assistance from the source image. Independent human verification is pending.
manual_result: Scores are provisional until the reference is checked by a human reader.
prompt_settings: The classroom workflow was tested on the original, grayscale and thresholded image with automatic page segmentation (PSM 1). A sparse-text setting (PSM 11) was then tested after the first outputs showed omissions.
ai_result: The initial run missed a complete breast-lump warning. A layout adjustment recovered it, but the heading still contained an error.
metric: Word and character error rates against the same 97-word draft reference, plus inspection of omitted warnings and commands.
norm: The full source image and a fixed reference transcription, with the scored regions and normalization rules documented. There is no independently verified human baseline yet, and no arbitrary pass mark.
guardrails: Keep the image beside the transcript; review every numbered warning and the main commands; retain raw outputs; document layout changes.
verdict: Useful for a draft transcription, with human review before publication.
---

[Return to the poster]({{ '/artifacts/obey-danger-signals/' | relative_url }})

## What the test covered

Optical character recognition, or OCR, is useful here because the archive needs searchable text as well as images. The test used the full poster, not a short sentence selected from it. It compared Tesseract 5.5.0 on the unchanged color image, a grayscale version, and the classroom notebook’s grayscale, Gaussian blur, and Otsu-threshold pipeline. The first three runs used the lab’s automatic page segmentation setting, PSM 1. A later, explicitly exploratory run used PSM 11, which is intended for scattered text. It was added after the initial outputs showed large omissions.

The comparison uses a 97-word draft transcription of the main message. Five fixed regions cover the heading, instruction, six warnings, sponsor, and closing instruction. The tiny production credit, signature, and WPA seal are outside that scoring scope. All runs processed the whole image; word-box coordinates were used afterward to score the same regions in a fixed reading order. Case and punctuation were normalized, and line-break hyphenation was joined. Words such as “not” and numbers were retained. Word error rate counts substitutions, deletions, and insertions relative to the reference; it is not the percentage of the poster’s meaning that is wrong. Character error rate was calculated separately with character tokens.

The reference was prepared by the assistant from visual inspection and still needs independent human checking. The figures are therefore provisional comparisons against a draft reference, not established human-versus-AI accuracy. No Gemini result is included: the uploaded lab retrieves its credential from Colab userdata, which was not available in this runtime.

## Results

| Input and setting | Word error rate | Character error rate |
| --- | ---: | ---: |
| Original color image, PSM 1 | 20.6% | 17.4% |
| Grayscale, PSM 1 | 95.9% | 95.1% |
| Classroom threshold pipeline, PSM 1 | 96.9% | 94.9% |
| Original image, sparse-text PSM 11 (additional test) | 7.2% | 2.6% |

## Why the omissions matter

The unchanged-image run had a word error rate of 20.6%. More important than the aggregate score, it omitted the complete breast-lump warning and the heading. The sparse-text follow-up reduced word error rate to 7.2% and recovered that warning. It still did not read the large word “OBEY” correctly. Some remaining errors affected list numbers or word boundaries rather than deleting an entire instruction. These cases should not all be treated as equally serious archival errors.

The omissions connect directly to the interpretation of the artifact. If a searchable transcription loses the breast warning, a researcher using the transcription could miss evidence about how the poster addressed breast cancer. If it loses “OBEY,” the text record also loses a word that helps establish the poster’s commanding tone. Neither problem is captured adequately by saying that most words were recognized. The grayscale and threshold runs performed much worse under the fixed PSM 1 setting, so the classroom preprocessing cannot simply be assumed to improve this poster. The engine logs also flagged sparse text; this single test does not isolate a universal cause or prove that one setting will work across the collection.

One distinction matters when interpreting these numbers. The initial output lost the whole sentence about a persistent lump or thickening, especially in the breast. That is a missing piece of subject information. The later output recovered that sentence but read “OBEY” as a stray character. This second error affects how the poster addresses its audience. A transcript that contains the warning signs but loses the command does not fully preserve the relationship between the public and medical advice that the exhibit analyzes.

Neither the overall error rate nor a literal phrase check is a complete measure of meaning. For example, “if you have” was sometimes joined into one word, and “Go” became “G0.” Those recognition errors affect the score, but they differ from losing an entire warning. The qualitative comparison therefore identifies what each error changes, rather than treating all errors as equally important.

## Is it ready for this archive?

For this artifact, Tesseract is useful for producing a draft transcription, but the tested outputs are not ready to publish automatically. The necessary guardrails are to keep the image available beside the text, check each numbered warning and the main commands, preserve raw output, and document any layout or preprocessing changes. The next validation step is for the student to correct or confirm the reference, rerun the recorded comparison if necessary, and check whether the same approach works on a second poster.

<details><summary>Read the source wording and the unedited outputs</summary>

<p>The source wording for warning 3 is: “ANY PERSISTENT LUMP OR THICKENING ESPECIALLY IN THE BREAST.” The original-image PSM 1 run omitted the whole warning; PSM 11 recovered it.</p>

<h3>Original color image, PSM 1</h3>
<pre class="transcription">Go to a physician
iFyouhave . . .

O ANY SORE THAT DOES NOT HEAL: PARTIC-
ULARLY ABOUT THE TONGUE, MOUTH OR LIPS

| 2) PERSISTENT HOARSENESS THAT
LASTS LONGER THAN TWO WEEKS

PERSISTENT INDIGESTION DEVEL-
OPING SUDDENLY IN MIDDLE LIFE

8 ANY IRREGULAR BLEEDING OR DIS-
CHARGE FROM ANY BODY OPENING

— 6) SUDDEN CHANGES IN THE FORM OR
RATE OF GROWTH OF A MOLE OR WART

U.S. PUBLIC HEALTH SERVICE IN COOPERATION WITH
THE AMERICAN SOCIETY FOR THE CONTROL OF CANCER

Do not wait for pain

MAZE BY MCR PRDGETSS oN TRATION» net ee
</pre>

<h3>Grayscale, PSM 1</h3>
<pre class="transcription">Go to a physician
iFyouhave.. .

</pre>

<h3>Classroom threshold pipeline, PSM 1</h3>
<pre class="transcription">Go te a physician
iFyeouhave .. .

</pre>

<h3>Original image, sparse-text PSM 11 (additional test)</h3>
<pre class="transcription">4

cancer’s danger signals

i

G0 to a physician

iF you have

.

.

O ANY SORE THAT DOES NOT HEAL: PARTIC-

ULARLY ABOUT THE TONGUE, MOUTH OR LIPS

rz) PERSISTENT HOARSENESS THAT

LASTS LONGER THAN TWO WEEKS

AW

ANY PERSISTENT LUMP OR THICK-

ENING ESPECIALLY IN THE BREAST

i

PERSISTENT INDIGESTION DEVEL-

OPING SUDDENLY IN MIDDLE LIFE

ANY IRREGULAR BLEEDING OR DIS-

|

CHARGE FROM ANY BODY OPENING

6) SUDDEN CHANGES IN THE FORM OR

{h

RATE OF GROWTH OF A MOLE OR WART

U.S. PUBLIC HEALTH SERVICE IN COOPERATION WITH

THE AMERICAN SOCIETY FOR THE CONTROL OF CANCER

ci)

ff

Do not wait for pain

DAWCE BY WCIO'S PHDRESS ONMANEETRATION - ROEAOL AAT PREECT
</pre>

</details>

## Method and records

The five scoring regions and the normalization were fixed before the initial runs. Region order was standardized for comparison; the engine’s order within each region was retained. The original image was not altered, and no OCR wording was manually repaired before scoring. This was one poster, with one recorded result per condition. The sparse-text test was an exploratory adjustment after the initial omissions, not a held-out validation.

- [Source image and reference scope]({{ '/artifacts/obey-danger-signals/' | relative_url }})
- [Full results and region scores]({{ '/assets/data/poster-ocr-results.json' | relative_url }})
- [Recorded protocol]({{ '/assets/data/poster-ocr-protocol.json' | relative_url }})
- [Tesseract’s guidance on image quality and page segmentation](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)
- [JiWER’s documentation on word and character transformations](https://jitsi.github.io/jiwer/reference/transforms/)

This is one form of AI analysis. The comparison uses Tesseract’s learned recognition system; no Gemini run or independently completed student transcription is claimed.
