# Corrections: the Lanfranco instance files are stored as LF, and their quoted hashes are of CRLF, 2026-12-15

Found on 2026-12-15, when MS saw that every push since the tomo I record (`aa85010`) had failed CI (`validate-data`, step "Count audit of the batch record"). The failures are all C9: a sha256 quoted in a record "matches no tracked file". By the last push there were six of them:

| Record                                           | Quoted sha256 of        |
|--------------------------------------------------|-------------------------|
| `NOTES-lanfranco-census-coding-2026-12-14.md`    | the T1 CSV              |
| `RULINGS-lanfranco-census-2026-12-15.md`         | the T1 and T2 CSVs      |
| `RULINGS-lanfranco-census-figures-2026-12-15.md` | the T1, T2 and T2S CSVs |

The pre-commit hook passed every time, because the hook runs on the maintainer's clone.

## Cause

The three coding chats wrote their instance files with Python's `csv` module, whose default line terminator is CRLF. The quoted hashes are of those files as written:

- T1: `04680d21…`;
- T2: `21c4af03…`;
- T2S: `0bec7703…`.

`.gitattributes` stores every CSV with LF (`*.csv text eol=lf`), so the committed blobs are the LF forms. The maintainer's working tree keeps the CRLF bytes it was given, and `check_counts.py` hashes files as they lie on disk, so the check passed locally. CI checks out the LF form, and nothing there has the quoted hash.

Each of the three files is CRLF throughout, with no lone CR or LF, even inside quoted fields. Converting the committed LF form back to CRLF therefore reproduces the coder's bytes and hash exactly. **The record is intact**: what was committed is what was coded, up to the line terminator.

The same cause stops `HistorEE_models/scripts/lanfranco_census.jl`, which refuses inputs whose sha256 differs from those quoted. In CI, which checks the codebooks out fresh, it would refuse all three.

## Repair

- **`scripts/check_counts.py`.** It now hashes every tracked file in three forms: as it lies, its LF form and its CRLF form (`line_ending_forms`). A quoted hash of either form matches.
  - Run on a copy of the tree with the three CSVs converted to LF, as CI sees them, the old checker gives the six C9 failures and the new one none.
  - On the maintainer's clone, both give none.
- **`HistorEE_models/scripts/lanfranco_census.jl`.** It accepts the LF bytes when their CRLF form has the quoted hash. No count changes.
- **No record is rewritten.** The quoted hashes stay as the coders printed them.

## For future bundles

The bundle README template should ask the coder to write CSVs with LF line endings (`lineterminator="\n"`), so that the hash printed is the hash committed. Until it does, `line_ending_forms` keeps a CRLF-written record checkable.
