# Real-world PCCP inventory (69 FDA AI devices)

Status: **inventory only, not a scored track.** These 69 rows are real FDA-authorized AI devices whose clearance letter was flagged as containing a PCCP. The file carries device metadata, not the change text, sources or labels required by the annotation protocol.

- `fda_ai_pccp_69.json` — 69 rows, fields: submission, device, company, date, panel, product_code, pathway, summary_url (guessed), fda_database_url.
- `fetch_fda.py` — reproducible fetch/filter from the public Arca CSV (`pccp_in_clearance_letter == yes`), no credentials.
- Source: https://www.arca.inc/data/ai-enabled-devices.csv (a public mirror of FDA's AI-enabled device list). FDA's own list: https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices

## What this is not

- Not part of the 42-question score.
- Not a label set: no `change`, `sources`, `expected_verdict`.
- Not clinical data: no patient records, no outcomes.
- The 510(k)/PMA summary PDFs were not fetched; `accessdata.fda.gov` returned 404 to scripted requests on 2026-12-11. They must be retrieved in a browser or by a human before annotation.

## Next

1. Retrieve the summary PDFs for the 69 submissions.
2. Extract the PCCP description / modification protocol / impact assessment / acceptance criteria.
3. Build 69 blind cases under the existing `annotation/ANNOTATION_PROTOCOL_v1.md`.
4. Get a second independent annotator and report Cohen's kappa; do not merge into the 42-question score.
**DOI:** [10.5281/zenodo.25091198](https://doi.org/10.5281/zenodo.25091198) — dataset inventory, CC-BY-4.0.
