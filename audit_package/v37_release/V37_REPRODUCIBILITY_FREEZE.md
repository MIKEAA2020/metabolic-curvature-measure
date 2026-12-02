# Bounded v37 reproducibility freeze for this audit increment

This checksum set freezes the **current manuscript files plus the PRECISE regulon score-to-TRN reproduction and 372-check port inventory**. It does not claim to freeze every manuscript input or certify the final release.

- Current upstream manuscript base: `73773b0613e7c47b5d87ce1c05f79950134e08b9` (the ordered patch replay, now including the regulon-provenance-row patch, reproduces the present `.tex` byte-for-byte).
- Locked P0 score source: `9085e1c57ce50915765e42c989642e3331471c5c`.
- PRECISE annotation and M3D source package: `c796b8907a00f36f4e951e5ce749a48ad583b92a`.
- Historical 372-check report/script snapshot: working branch base `7feed5a139bff7a5ed2faf7a18337e0ed1bb729c`; the report is for v22/v15 and is retained as a legacy comparison only.

`V37_REPRODUCIBILITY_FREEZE.sha256` lists hashes for 33 files: manuscript source/PDF, its build inputs, the score and TRN inputs, score-join script and row-level outputs, historical 372-check script/result, first-pass 372-row port inventory, and relevant verifiers/logs. Verify them from this directory with:

```bash
sha256sum -c V37_REPRODUCIBILITY_FREEZE.sha256
```

The freeze is bounded: mathematical certificate source files and all other numeric manuscript inputs are not all included in this list. The full release gate remains open until the 372 historical checks are individually triaged, applicable v37 checks are run against a complete frozen package, and the remaining claim-to-artifact / M3D mapping joins are documented.
