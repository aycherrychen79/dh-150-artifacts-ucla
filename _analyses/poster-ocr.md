---
title: Reading the words without losing the warning
permalink: /analyses/poster-ocr/
task_type: Transcription (OCR)
artifact: Obey cancer’s danger signals
tool: Tesseract 5.3.4 and Gemini
reference_heading: Checked poster text
manual_approach: I compared each tool’s output with the same 97-word transcription, which I checked against the poster.
manual_result: The reference includes the six warnings and the instructions telling viewers when and where to seek help.
prompt_settings: I followed the classroom lab. Tesseract read the processed black-and-white image. Gemini read the original image and was asked to copy its text exactly.
ai_result: Tesseract missed the heading and the instruction to visit a physician. Gemini matched the checked main text after differences in case, punctuation and spacing were removed.
metric: Word error rate counts the word changes needed to match the reference. Character error rate makes the comparison letter by letter, including spaces.
norm: Both tools were scored against the same checked text. I excluded the small production credit and ignored differences in capitalization, punctuation and spacing.
guardrails: Check the six warnings and the words telling viewers what to do. In this run, Tesseract lost “not” from “Do not wait for pain.” Keep the image beside the transcript so readers can also see the design.
verdict: I would use Gemini’s checked main text for this poster. I would correct the Tesseract transcript before publishing it.
---

[Return to the poster]({{ '/artifacts/obey-danger-signals/' | relative_url }})

## What I wanted to find out

This poster does more than name symptoms. It tells viewers to “OBEY,” visit a physician, and act without waiting for pain. I wanted to know whether OCR would preserve those instructions as well as the symptom list. If a transcript keeps the health terms but drops the directions, a reader searching the archive could find the right subject and still get an incomplete account of the poster’s message.

I used the classroom lab to compare Tesseract and Gemini with a checked 97-word transcription. Tesseract received the image after grayscale conversion, blur and conversion to black and white. I kept the lab’s automatic layout setting, PSM 1. Gemini received the original image with a prompt asking it to copy the text exactly, without commentary or spelling corrections. The saved run used Tesseract 5.3.4 and requested `gemini-3.5-flash-lite`.

## What the scores show

| Tool | Word error rate | Character error rate |
| --- | ---: | ---: |
| Tesseract | 32.99% | 16.64% |
| Gemini | 0.00% | 0.00% |

Tesseract’s word error rate represents 32 word edits against the 97-word reference. This does not mean that exactly one-third of the poster’s meaning disappeared. A missing word, an extra word and a misspelled word all contribute to the score. Their effects on a reader can be very different.

Gemini matched the main text after the scoring code removed differences in capitalization, punctuation and spacing and joined words split by a hyphen across lines. The score still counts numbers and words such as “not.” Both scoring copies leave out the last line, which contains the small production credit or its corresponding OCR noise. The complete outputs are available below so that this exclusion can be checked.

## Which errors change the reading?

| Part of the poster | Source wording | Tesseract output |
| --- | --- | --- |
| Heading | OBEY cancer’s danger signals | Missing |
| Direction to seek care | Go to a physician if you have | Missing |
| First warning | DOES NOT HEAL | COES ROT HEAL |
| Closing instruction | Do not wait for pain | of wait for pain |

The missing physician instruction is especially important. On the poster, “if you have” introduces the six warnings and gives them a purpose: they are reasons to seek medical attention. Tesseract starts with the first symptom instead. Someone using only that transcript would see a list of bodily changes without the sentence explaining what to do about them. The tool has lost the link between observing one’s body and consulting a doctor, which is central to my reading of this collection.

The two errors involving “not” also need separate attention. In the first warning, “does not heal” identifies a sore that persists. “COES ROT HEAL” no longer clearly states that condition. At the bottom, “of wait for pain” loses the instruction not to wait. I would not read this garbled phrase as a clear command to delay care, but it no longer communicates the original warning either. These errors damage the conditions for action: what kind of change matters and when the viewer should respond.

Other mistakes have different consequences. The breast-lump warning is present, although “thickening” becomes “THKK-ENING.” Several list numbers turn into letters or other numbers. These mistakes make the transcript harder to read, but they do not remove the entire warning. The sponsor’s name is also badly misspelled. That could interfere with finding the poster through an institution’s name, even when a search for “breast” still succeeds. A single error rate combines all these problems; reading the output shows which uses of the archive each mistake could affect.

## What the 0% result leaves out

Gemini preserves “OBEY,” but the score does not tell us how that word looks. On the image it is large and visually distinct from the warning list. Our scoring removes capitalization, so even the difference between “OBEY” and “obey” does not affect the result. That is reasonable for checking wording, but it means the score cannot measure whether a transcript preserves the force of the heading. The body diagram and the lines linking it to the warnings are also outside this text comparison.

The excluded production credit raises another question. Leaving it out makes the scores describe the main health message. However, this archive is specifically about WPA posters, so information about their production still matters. A 0% result on these 97 words cannot establish that a tool has preserved everything needed to document the object. I keep the creator and WPA information in the exhibit’s metadata and preserve the full image alongside the text.

## What I would use

For this poster, I would use the checked Gemini main text as the readable transcript and correct Tesseract’s output before publishing it. I would check the heading, the physician instruction and every warning against the image, especially the words defining timing or persistence. The original outputs belong in the analysis because they show what the tools actually produced.

This result compares the classroom methods as I used them. The tools received differently processed images, so I cannot tell from this run whether Tesseract’s errors came from preprocessing, layout detection or recognition. Testing those possibilities would require changing one part of the setup at a time. For the next poster, I would keep the same comparison and ask whether its main instructions survive, rather than assume that Gemini’s 0% here settles the question for all seven objects.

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

## Test records

The records below preserve the checked text, both original outputs and the calculation rules. I did not fix recognition errors in the copies used for scoring.

- [Checked poster text]({{ '/assets/data/poster-ocr-reference.txt' | relative_url }})
- [Original outputs and scores]({{ '/assets/data/poster-ocr-results.json' | relative_url }})
- [Test settings and scoring rules]({{ '/assets/data/poster-ocr-protocol.json' | relative_url }})
