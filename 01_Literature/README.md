# Literature management

Source of truth: `references.csv`. The Excel workbook is an editor/dashboard version of this same dataset and should be synchronized via CSV export.

Statuses:
- `candidate_needs_verification`: title/metadata known or suggested but no current authoritative check of all bibliographic details.
- `publisher_link_known`: publisher/official URL is known; page/year/pages may still require verification.
- `verified_full`: source metadata checked manually against the publisher or library; date, DOI, pages/volume verified.
- `excluded`: duplicate, incorrect, or out of scope.

The initial records intentionally do not claim `verified_full`. eLIBRARY EDN numbers must be inserted only from the actual eLIBRARY entry; never guessed. No paper PDFs are bundled. Do not commit copyrighted papers to a public repo.