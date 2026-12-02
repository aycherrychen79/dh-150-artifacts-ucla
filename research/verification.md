# Research and methods review — 1 December 2026

This is a source and implementation record, excluded from the public Jekyll pages. It is not the final essay or an additional AI analysis form.

## Decision

After reviewing all twelve CDC story pages, the selected six are Meagan; Jackie; Emily and Caroline (one joint entry); Cara; Charity; Carletta. This supersedes the earlier selection of Cassie and Marleah. Those two remain useful alternatives, not entries in the current collection. Only Charity's exhibit is published so far. The current essay page remains a working outline.

The current argument examines how these stories encourage action by addressing relevance, options, and difficulty or support. Close readings should explain how introductions, paired voices, contrasts, and endings build that appeal. Do not claim that the CDC suppresses difficult feelings, that all narrators remain distressed, or that the archive represents every breast cancer experience. These are selected and published campaign accounts, not unedited interviews or clinical measures.

## Primary sources re-read

- Campaign aims: https://www.cdc.gov/bring-your-brave/about/index.html — campaign launch in 2015 and educational goals. Do not confuse campaign launch, story-page date, and video production date.
- Charity: https://www.cdc.gov/bring-your-brave/stories/charity.html — loss and no regrets; comedy and difficult emotions. Distinguish the written page from the video's spoken account.
- Charity transcript: https://www.cdc.gov/cancer/videos/breast/bringyourbrave/charity/one-face-to-breast-cancer/one-face-to-breast-cancer_AD_transcript.pdf — full spoken account checked against the saved eight passages. The emcee, music, and descriptive text are excluded from the analysis. The spoken ending does encourage talking to a doctor.
- Carletta: https://www.cdc.gov/bring-your-brave/stories/carletta.html — accepting help, permission for difficult feelings, and limits of bravery language.
- Cassie: https://www.cdc.gov/bring-your-brave/stories/cassie.html — affirmative account of preventive surgeries and continued family conversations. Do not reduce her account to a counterexample of false positivity.
- Marleah: https://www.cdc.gov/bring-your-brave/stories/marleah.html — ongoing screening, uncertainty, and revisable decisions. Current page reports updated 15 September 2026; others checked here display 24 September 2024. These are page dates.
- Emily and Caroline: https://www.cdc.gov/bring-your-brave/stories/emily-caroline.html — different decisions and mutual support; Caroline reports an abnormal screening finding. The comparison does not establish equivalence of clinical indications or outcomes.
- Cara: https://www.cdc.gov/bring-your-brave/stories/cara.html — cancer treatment, complications, family-planning costs, community, and representation. Her mastectomy was treatment, unlike the preventive surgeries discussed elsewhere.

## Scholarship actually inspected

1. Mary K. DeShazer, Mammographies (University of Michigan Press, 2013), chapter 4, printed pp. 92–95. Full open PDF accessed via https://www.fulcrum.org/ebooks/k643b256t/download?locale=en; DOI https://doi.org/10.3998/mpub.5571825. Supports reading humor as compatible with fear and critique of emotional expectations. Does not establish Charity's political intent or study the CDC stories.
2. Kelly Pender, Being at Genetic Risk: Toward a Rhetoric of Care (Pennsylvania State University Press, 2018), publisher's introduction excerpt, https://www.psupress.org/books/titles/978-0-271-08210-3.html. Supports attending to practices of care beyond a decision. Do not claim a complete-book reading or attribute CDC findings to Pender.
3. Ann Jurecic, Illness as Narrative (University of Pittsburgh Press, 2012), printed pp. 3–4 of the publisher's chapter excerpt: https://upittpress.org/wp-content/uploads/2022/02/9780822961901exr.pdf. Supports attentive reading without assuming every affirmative narrative conceals manipulation. Three humanities sources have inspected relevant passages. The revised outline also includes the two health-communication sources noted below; the full essay remains unwritten.
4. Marco Tulio Ribeiro et al., Beyond Accuracy: Behavioral Testing of NLP Models with CheckList (ACL 2020), pp. 4902–04, https://aclanthology.org/2020.acl-main.442.pdf. Supports targeted linguistic checks. Our small checks are not a full CheckList evaluation.
5. Hutto and Gilbert's VADER paper is cited using the original authors' README and NLTK reference. Full-paper fetches from author hosts failed during this review; no new performance claim is based on unseen pages. Documentation actually inspected: https://github.com/cjhutto/vaderSentiment and https://www.nltk.org/_modules/nltk/sentiment/vader.html.

6. Amy McQueen et al., “Understanding Narrative Effects,” Health Psychology 30.6 (2011): 674–82, https://pmc.ncbi.nlm.nih.gov/articles/PMC3217077/. Full methods, results, and discussion inspected. Different videos and an older African American study population: do not transfer observed effects to this CDC collection. Negative affect does not have uniformly beneficial effects.
7. Sunita Kapahi Theiss et al., “Getting beyond impressions,” mHealth 2 (2016): 41, https://pmc.ncbi.nlm.nih.gov/articles/PMC5102332/. Abstract and introduction inspected. Online engagement measures do not demonstrate a change in health behavior.

Additional primary pages read for the current selection: Meagan, https://www.cdc.gov/bring-your-brave/stories/meagan.html; Jackie, https://www.cdc.gov/bring-your-brave/stories/jackie.html. Meagan’s benign lump is a symptom-care story, not a recommendation for routine screening at twenty-two. Jackie’s paternal family history and provider response matter alongside individual initiative.

CDC institutional context: September 2024 committee proceedings, printed p. 6, https://www.cdc.gov/breast-cancer/media/acbcyw/acbcyw-september-2024-minutes-508.pdf. Describes isolation and asking for support; does not establish individual video effects.

Mol and Sulik were explored as possible later sources. No new site claim relies on their inaccessible full excerpts in this review. Do not count a search result as a completed close reading.

## Original experiment verified

Read the user-provided Charity_Analysis_Results.zip directly. The saved manual reference predates the Gemini request; labels are entered through the notebook's input loop. Requested and returned model IDs both report gemini-3.5-flash-lite. Prompt, output explanations, ambiguity flags, and settings are now preserved in the site's data records. Original completion timestamp is 2026-12-01 05:49 UTC, corresponding to 30 November in Los Angeles.

The original 7/8 Gemini, 2/8 VADER, and 4/8 always-neutral results remain unchanged. Passage-five neutral is questioned in subsequent interpretation, not silently relabeled. Passage-eight agreement is also questioned because rhetorical encouragement and expressed emotion may be conflated. One human reference and one Gemini run do not establish general accuracy.

## Additional checks actually run by the assistant

- NLTK 3.10.4; all eight original compound scores reproduced exactly to four decimal places.
- ±0.33 cutoffs confirmed in both supplied AccessingAIandSentiment notebooks. Official VADER README documents typical ±0.05 cutoffs. All eight saved labels are identical at those two settings; agreement stays 2/8. No score falls on a cutoff boundary.
- Existing passage-four diagnostic retained: removing the medical word positive changes +0.5574 to 0.
- Passage-six effective rule-adjusted contributions are shock −1.6, like +1.207, best +3.2. The raw lexicon match kind is skipped by NLTK's kind-of rule and must not be described as an active positive contribution.
- P6 original +0.5868; removing only kind of like +0.3818; replacing only best with right −0.1010; both modifications −0.3818. These are diagnostic copies, not revised testimony or a corpus-wide paraphrase test.
- P1 name substitution Charity → Alex lowers +0.8779 to +0.8074, with no label change. This is a lexical sensitivity example, not evidence of a demonstrated demographic bias or category error in that passage.
- No new Gemini request, second annotator, or additional AI analysis form was produced.

Reproduction script: scripts/recheck_charity_sentiment.py. Saved results: assets/data/charity-sentiment-sensitivity.json. It uses the official NLTK lexicon and records a SHA-256 digest.

## Website changes

Home and argument outline now use the same thesis. Charity's entry distinguishes written and spoken sources and avoids attributing an anti-CDC position to her. The content note is above the video. The analysis includes concrete evidence, a stricter tool-specific readiness assessment, target-of-feeling and annotation-task issues, full original explanations, threshold provenance, and tested sensitivity checks. No About page or new navigation section was added.

## Still required for the final project

Publish the other five entries; bring object notes to at least 1,000 words total; complete four additional distinct AI methods with justified manual comparisons; write the 1,500–2,000-word essay using at least five scholarly sources, at least three humanities. Tonight's presentation needs one near-final exhibit and an analysis actually run; the whole final archive need not already be complete.
