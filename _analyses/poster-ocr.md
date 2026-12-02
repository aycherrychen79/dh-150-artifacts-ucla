---
title: Reading the words without losing the warning
permalink: /analyses/poster-ocr/
task_type: Transcription (OCR)
artifact: Obey cancer’s danger signals
tool: Tesseract 5.3.4 and Gemini (requested model gemini-3.5-flash-lite)
reference_heading: Human-checked reference text
manual_approach: I checked and confirmed the poster’s 97-word main message against the source image. ChatGPT prepared the initial transcription; I confirmed it before the final scoring run.
manual_result: The reference covers the title, referral instruction, six numbered warnings, sponsor and closing instruction.
prompt_settings: I used the classroom OCR lab. Tesseract read the grayscale, blurred and black-and-white image with the original automatic layout setting (PSM 1). Gemini received the original image and a request for an exact transcription.
ai_result: Tesseract had a 32.99% word error rate and 16.64% character error rate. Gemini had 0% on both measures for the normalized main text.
metric: Word and character error rates against the same checked 97-word reference, followed by close reading of missing or altered instructions.
norm: The source poster and one student-checked reference. Both outputs exclude the final production-credit line for scoring; case, punctuation and whitespace are normalized. No arbitrary pass mark is used.
guardrails: Retain the image and raw outputs; check negation, numbered warnings and referral instructions; distinguish transcription accuracy from visual interpretation.
verdict: Gemini matched the checked main text in this run. Tesseract needs correction before publication; both workflows require review on further posters.
---

[Return to the poster]({{ '/artifacts/obey-danger-signals/' | relative_url }})

## What I compared

I used the classroom OCR lab to compare two ways of extracting text from Harry Herzog’s poster. Tesseract read a version processed through grayscale conversion, Gaussian blur and Otsu thresholding. I kept the lab’s original automatic page-layout setting, PSM 1. Gemini received the original uploaded image and a prompt asking it to transcribe the words exactly, without correcting spelling or adding commentary. The saved notebook records Tesseract 5.3.4 and requests the Gemini model `gemini-3.5-flash-lite`.

The reference contains 97 words from the poster’s main message: its title, direction to visit a physician, six numbered warnings, institutional sponsor and closing instruction. ChatGPT prepared the first transcription. I then checked and confirmed the wording against the poster before calculating the final scores. This is one student-checked reference, rather than a comparison among several independent human transcribers.

## Results

| Tool and input | Word error rate | Character error rate |
| --- | ---: | ---: |
| Tesseract, classroom black-and-white pipeline, PSM 1 | 32.99% | 16.64% |
| Gemini, original image | 0.00% | 0.00% |

These numbers describe the main text after normalization. Case and punctuation were removed, whitespace was standardized, and words split by a hyphen across lines were joined. Numbers and words such as “not” were retained. Word error rate counts substitutions, deletions and insertions relative to the reference; character error rate makes the comparison at the character level. Neither percentage measures how much of the poster’s meaning has been preserved.

The final line in each saved output belongs to the small production credit or its corresponding OCR noise. I excluded that line from both scoring copies because the credit is outside the 97-word reference. The unedited outputs remain below. This exclusion applies to these particular outputs, rather than being a general rule for removing the last line of every poster. Gemini’s 0% therefore means an exact match to the normalized main text, not a perfect reproduction of every printed mark or visual feature.

## Why the errors matter

Tesseract recovered the breast-lump warning in this run, although it misspelled “thickening.” The important omissions occurred elsewhere. It did not retain the heading “OBEY cancer’s danger signals” or the referral instruction “Go to a physician if you have.” Those phrases tell the viewer how to use the list. Without them, a searchable transcript retains symptoms while losing the direction to take those observations to a doctor.

The closing instruction shows an even more specific problem:

| Source wording | Tesseract output | Gemini output |
| --- | --- | --- |
| Do not wait for pain | of wait for pain | Do not wait for pain |

The Tesseract version loses the explicit negation. It no longer clearly communicates the poster’s instruction to act before pain appears. It would be too strong to say that the garbled phrase becomes a coherent command to wait, but the original warning is no longer intact. This error matters more to my interpretation than an isolated misspelling because it changes the language that organizes the viewer’s response.

The missing “OBEY” also affects the archive’s argument. That word gives the heading a commanding tone. A transcript can preserve many symptom terms while losing evidence of how the poster addresses its audience. Losing the referral instruction further weakens the connection between public observation and medical authority. Together, these omissions show why a general accuracy score is insufficient for deciding whether an OCR transcript represents this artifact well.

## Is it ready for this archive?

Gemini preserved all the normalized main wording in this example. I can use that result to support a checked transcription, while keeping the full image visible so readers can examine typography, layout and imagery. The Tesseract output would need correction before it could serve as the archive’s published transcript. Its original output is useful as evidence of the tool’s limitations, rather than as a replacement for the source.

This comparison evaluates the classroom workflows as used: Tesseract received a processed image and Gemini received the original. It does not isolate the recognition engines under identical image conditions, and one poster cannot establish performance across the collection. The next extension is to test another poster and ask whether the same workflows preserve its important commands. I also plan to develop the historical comparisons across the seven artifacts and integrate more scholarship into the final paper.

## Read the checked reference and raw outputs

<details><summary>Checked 97-word reference text</summary>
<pre class="transcription">OBEY cancer&#x27;s danger signals

Go to a physician if you have

1 ANY SORE THAT DOES NOT HEAL PARTICULARLY ABOUT THE TONGUE MOUTH OR LIPS
2 PERSISTENT HOARSENESS THAT LASTS LONGER THAN TWO WEEKS
3 ANY PERSISTENT LUMP OR THICKENING ESPECIALLY IN THE BREAST
4 PERSISTENT INDIGESTION DEVELOPING SUDDENLY IN MIDDLE LIFE
5 ANY IRREGULAR BLEEDING OR DISCHARGE FROM ANY BODY OPENING
6 SUDDEN CHANGES IN THE FORM OR RATE OF GROWTH OF A MOLE OR WART

U.S. PUBLIC HEALTH SERVICE IN COOPERATION WITH THE AMERICAN SOCIETY FOR THE CONTROL OF CANCER

Do not wait for pain</pre>
</details>

<details><summary>Unedited Tesseract output</summary>
<pre class="transcription">( ANT SORE THAT COES ROT HEAL PARTIC~
ULARLY ASQUT THE TONGUE, MOUTH OR LIPS

Zz PERSISTENT HOARSENESS THAT
LASTS LONGER THAN TWO WEEKS

TD any PERSISTENT LUMP OR THKK-
ENING ESPECIALLY IN THE BREAST

44 PERSISTENT INDIGESTION DEVEL-
OPING SUDDENLY IN MIDDLE LIFE

2D AMY IRREGULAR BLEEDING OR DIS-
CHARGE FROM ANY BODY OPENING

y SUDDEN CHANGES IN THE FORM OR
RATE OF GROWTH OF A MOLE OR WART

US PUBLIC KEALTH SERVICE IN COOPERATION WITH
THE AMAEPICAM SOCILTY FOR THE COMTAOL OF COMER

of wait for pain

o2UNnN!l ennveye</pre>
</details>

<details><summary>Unedited Gemini output</summary>
<pre class="transcription">OBEY cancer&#x27;s danger signals
Go to a physician if you have . . .
1 ANY SORE THAT DOES NOT HEAL - PARTICULARLY ABOUT THE TONGUE, MOUTH OR LIPS
2 PERSISTENT HOARSENESS THAT LASTS LONGER THAN TWO WEEKS
3 ANY PERSISTENT LUMP OR THICKENING ESPECIALLY IN THE BREAST
4 PERSISTENT INDIGESTION DEVELOPING SUDDENLY IN MIDDLE LIFE
5 ANY IRREGULAR BLEEDING OR DISCHARGE FROM ANY BODY OPENING
6 SUDDEN CHANGES IN THE FORM OR RATE OF GROWTH OF A MOLE OR WART
U.S. PUBLIC HEALTH SERVICE IN COOPERATION WITH THE AMERICAN SOCIETY FOR THE CONTROL OF CANCER
Do not wait for pain
MADE BY WPA FEDERAL ART PROJECT NYC</pre>
</details>

## Method and records

The results below were recorded in my completed Colab notebook. The downloadable records preserve both raw outputs, final scores and the checked reference. The method record documents the different preprocessing, scoring scope and normalization. No recognized words were manually repaired in the scoring copies.

An earlier assistant-run pilot used a different runtime and scoring method. It remains in the repository’s earlier revision history; its scores and missing-breast-warning example are not the results of this student-run comparison.

- [Checked reference text]({{ '/assets/data/poster-ocr-reference.txt' | relative_url }})
- [Raw outputs and scores]({{ '/assets/data/poster-ocr-results.json' | relative_url }})
- [Method and limitations]({{ '/assets/data/poster-ocr-protocol.json' | relative_url }})
