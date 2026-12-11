# E — numerical selector-face screen review (v51)

## Scope

The deposited v51 artifacts contain a numerical three-stage pFBA screen
(ordinary WT plus 1,516 single-gene knockouts), using the deposited
model, selector tolerances and seeded binary64 weight vector. The
screens are numerical evidence only, not exact uniqueness certificates.

## What the face test establishes

For each solved instance, the screen fixes the stage-3 weighted
objective at the selected value and tests the resulting numerical face
with two generic objective probes. A materially different feasible
flux is a direct numerical non-uniqueness witness. If neither probe
finds one, this establishes only **no alternate point was found by
those two probes**. It does not bound the diameter of the optimal face
and does not imply numerical or exact uniqueness.

The deposited full-screen JSON uses the field
`numerically_unique_stage3`; that name overstates what the two probes
establish. The screen code has therefore been revised to report
`no_alternate_found_in_two_probes` and
`alternate_witness_found_in_two_probes` instead. The full-screen
JSON/JSONL remain preserved as historical artifacts; the seven-case JSON
was freshly generated with the revised schema.

## Review of deposited outputs

The saved full JSON has 1,517 rows. All rows have solver status `ok`,
all face tests are marked `optimal`, all old
`numerically_unique_stage3` flags are true, and the saved summary lists
zero nonunique or inconclusive outcomes. Parsing the artifact gives a
maximum observed two-probe L1 change of about `6.90e-9`; this is not an
upper bound on face diameter. The `b0116` row records 12 successful
solver retries, with probe changes below `4.4e-9`.

The saved tolerance sweep has these maximum selected-flux L1 changes:

| tolerance scale | maximum L1 change | instance |
|---|---:|---|
| 10x | 4.5414e-4 | b0116 |
| 100x | 4.9956e-3 | b0116 |
| 1000x | 5.0410e-2 | b0116 |

These are output comparisons under the declared tolerance sweep, not
exact stability bounds. The screen is consistent with the generic-
weight theorem but does not prove that this particular seeded
binary64 vector avoids its exceptional hyperplanes.

I freshly reran the seven-instance panel (WT, four single-KO cases and
two double-KO cases) with the revised script. All seven face LPs solved;
no alternate witness was found above the `1e-6` L1 threshold, and the
largest observed change was `7.6619e-9`. These are observations from two
probes, not exact face-diameter bounds. The refreshed seven-case JSON
uses the explicit no-witness fields. I parsed the deposited full-screen
JSON artifacts and checked their counts and reported maxima, but did
not independently rerun all 1,517 LP instances.

An earlier background attempt was stopped at 25/1,517 after roughly
509 seconds. The deposited full JSONL was restored byte-for-byte from
the fetched v51 snapshot (SHA-256
`89f192e1e9388693ed776c76e92a78d38196b9da45eadf785b3132730b799ef5`).
A fresh full-screen run has now been launched with the revised schema and
a separate output prefix,
`selector_uniqueness/refresh_20261207/genome_wide_screen_v51`, leaving
those historical files untouched. At the time of this report update it
had completed 25/1,517 tasks (all 25 solver status `ok`; 25 had no
alternate found in two probes; zero witnesses and zero inconclusive
outcomes) in 341 seconds. This is a partial numerical screen only; the
full rerun remains active and will take several hours at the observed
throughput.

## Code and next exact step

The selector scripts locate the root-level `companion_v41` model used
by this repository, with a fallback for the older
`companion_v50_release/companion_v41` layout. Their status labels now
avoid equating “no sampled witness” with uniqueness. The seven-case
artifact has been regenerated with the revised schema; the active
full-screen rerun uses that schema and writes separately. Its saved
summary should be reviewed only after all 1,517 tasks complete.

A defensible uniqueness result requires exact stage objectives and a
complete face test—for example, exact coordinate minimum/maximum ranges
(or a separately proved face/edge criterion) for selected cases. The
current two-probe screen does not provide that. Its scope is limited to
the deposited model, media, single-gene knockouts, selector and
numerical tolerances; it is not a biological stability or empirical
validation result.
