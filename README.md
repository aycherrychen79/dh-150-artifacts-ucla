# Seeking Cancer Care

A DH 150 archive using the professor’s Jekyll template and GitHub Pages.

The current collection consists of seven New York WPA cancer posters, c.1936–1938. Each has an image, catalog record and interpretive note. The main interpretive notes total 1406 words, excluding metadata, transcripts and source lists.

The site includes one completed classroom OCR comparison using Tesseract and Gemini. The 97-word main-text reference was checked against the source poster. Tesseract scored 32.99% WER and 16.64% CER; Gemini scored 0% on both measures for the normalized main text. The analysis preserves the raw outputs, scoring scope and limitations.

Four further forms of analysis and the complete 1,500–2,000-word paper are still in progress. The current paper page is a comparative draft, not a finished final submission.

## Editing

- Exhibits: `_artifacts/`
- OCR analysis: `_analyses/poster-ocr.md`
- Home: `index.md`
- Essay draft: `paper.md`
- Method records: `assets/data/poster-ocr-results.json` and `assets/data/poster-ocr-protocol.json`

The earlier CDC work is retained under `research/previous-cdc/`, outside the published Jekyll collection. The template’s collections and page layouts are retained. The OCR page identifies the checked reference used for both tools.

GitHub Pages uses `main` and the repository root. Keep `baseurl` as `/dh-150-artifacts-ucla` and `url` as `https://aycherrychen79.github.io`.
