# Full final tune report (final-full-tune subagent)

Updated: 2027-01-01 12:56 Beijing. All prices from official ForShor-Rust v1.2.1
(`/mnt/g/Project/ForShor/sprint10/bin/forshor`, edition `f23a2e56…`), **non-hosted** path
(the path official Full rows use; local `--hosted-rules` refuses gidney+shave that the
official non-hosted path accepts, see §1).

## 0. Final deliverable

**`candidate_final_t4098.json`** (also `candidate_final_t4097.json`; only
`request.bands[0].threshold` differs: 4098 vs 4097, price identical).

| field | value |
|---|---|
| Q | 20679 |
| T | 40,681,133,272.797203 = 68251616004250561659 / 1677721600 |
| Q×T | 841,245,154,948,173.38 |
| toffoli | 5,369,013,796 |
| ledger | 4.9999e-3 (strictly < pool 0.005 at delta=1e-2; 1e-7 absolute margin) |
| delta presets | `1e-2` OK; `3e-4`, `1e-4`, `1e-6` refused (`ledger_not_strictly_below`) → 1e-2-only publication |
| policy title | 97 chars (≤120) |
| file size | 65,630 bytes (≤2 MiB) |
| policyDigest (threshold 4098) | `c60ddedaf601f8e634cd1ec8a09efc98bea53f4c42ac6db7d52a24dfd88f587f` (= PR#692 current head digest) |
| policyDigest (threshold 4097) | `8d8b941d5cc6af34d95b827de7d565f9b72d28e95869eabbe10662ef41eda4e3` (unused) |

Comparison (live snapshot `363ce75d…`, Full 1e-2):
- #1 PR#694 `ZaMalik123_sub31` T = 41,529,625,475.648605 → candidate is **848,492,202.85 lower (2.043%)**
- #2 PR#690 `ssenge_sub148` T = 41,553,242,528.80299 → **872,109,256.01 lower (2.099%)**
- Lead's PR#692 all-delta head (`152ef0dd`) T = 41,550,143,085.07336 → candidate is 869,009,812.27 lower.

### Candidate construction (relative to PR#694 policy, only 4 changes)

1. `submitted.submitted_modexp.site_eps` =
   `[{"num":"136547973173829697536","den":"10000000000000000000000000"},
     {"num":"42719478728215592960","den":"10000000000000000000000000"},
     {"num":"136535870336697659193","den":"10000000000000000000000000"}]`
   (same ratios as PR#690/#694, scaled so ledger ≈ 4.9999e-3 < 0.005)
2. `submitted.submitted_modexp.readout_eps` = `{"num":"1","den":"10000000000"}` (1e-10)
3. `request.bands[0].threshold` = 4098 (or 4097 for a different digest; price-neutral)
4. `title` = "Full windowed: PR694 re-pointed U1/U5 + budget-tight eps & readout precision (Q=20679, T=40.681B)"

Everything else (request bands/tree, sites u1/u2/u5 from PR#694, lookup/runs/readout/synthesis)
is PR#694 verbatim.

## 1. Baseline reproduction (official v1.2.1, non-hosted)

| policy | Q | T | official row T | match |
|---|---:|---:|---:|---|
| PR#690 `ssenge_sub148` | 20679 | 41,553,242,528.80299 | 41,553,242,528.802986 | exact |
| PR#691 `ZaMalik123_sub30` | 20679 | 41,553,863,532.51779 | 41,553,863,532.51779 | exact |
| PR#688 `pqc-ruqa-sec_sub18` | 20679 | 41,554,100,263.47087 | 41,554,100,263.47087 | exact |
| PR#686 `ZaMalik123_sub29` | 20679 | 41,560,558,397.80195 | 41,560,558,397.80 | exact |
| PR#684 `ssenge_sub147` | 20679 | 41,606,514,036.19572 | 41,606,514,036.20 | exact |
| PR#694 `ZaMalik123_sub31` | 20679 | 41,529,625,475.648605 | 41,529,625,475.64861 | exact |
| PR#681 `ZhangJ83_sub10` | 20679 | 42,636,260,961.40587 | 42,636,260,961.40587 | exact |

Method: `pricer.price_full(policy, delta, hosted=False)` — pass only the accepted top-level
fields `[board, delta, experiment, head, phaseProductEntry, power_order, request, sizes, submitted]`
and **explicitly override `delta`** (otherwise the policy's own `delta=1e-2` wins).
`--hosted-rules` was NOT used: it refuses gidney+shave with `shave_options`, while the
official Full rows (e.g. PR#688, PR#690, PR#694) were all accepted on the non-hosted path.

`--hosted-rules` was NOT used: it refuses gidney+shave with `shave_options`, while the
official Full rows (e.g. PR#688, PR#690, PR#694) were all accepted on the non-hosted path.

## 2. Cost decomposition (PR#688 example; same shape for #690/#694)

`T = 158 * (U1 + U2 + U5) + 4*toffoli + readout_t + 8466`

- `toffoli = 5,369,013,796`; lookup T is already inside `4*toffoli`:
  width-26 lookup T = 134,234,104 = 4×33,558,526; width-25 = 67,125,240 = 4×16,781,310;
  `12*16,781,310 + 146*33,558,526 = 5,100,920,516` lookup toffoli, plus 268,093,280 other.
- `readout_t = 3,019,049` at readout_eps=1e-14 (102,075 rotations), independent of site eps.
- Site T depends on declared `site_eps`: `T_i ≈ a_i + b_i ln(1/eps_i)`; b_i proportional to
  the original eps ratios (verified), so proportional scaling is the optimal allocation.

### Error ledger model (verified)

`ledger = 158*(site_eps_u1 + site_eps_u2 + site_eps_u5) + readout_rotations*readout_eps + 2*prep_error`

- pool at delta=1e-2 is **delta/2 = 0.005** (refusal text: "error pool bound (1/200 at delta = 1e-2)").
- prep error (2 occurrences) = 8.627861394900616e-12 (fixed).
- Each top policy tuned site_eps total to ≈ 5e-7 so it just fits delta=1e-6's pool (5e-7).
- Because `readout_rotations*readout_eps` is linear in readout_eps for eps ≥ 1e-13, and
  site rotation T is far more budget-efficient than readout T (≈1.8e10 T per ledger unit for
  sites vs ≈1e9 for readout), the optimum puts nearly all 0.005 into site_eps and chooses
  readout_eps at a plateau boundary.

### Readout_eps plateau scan (site structure fixed; readout T / ledger)

| readout_eps | readT | note |
|---|---:|---|
| 1e-14 (base) | 3,019,049 | |
| 1e-13 | 2,846,047 | step |
| 1e-12 | 2,665,990 | step |
| 1e-11 | 2,478,455 | step |
| **1e-10** | **2,293,944** | **optimum when site budget re-optimized** |
| 3e-10 | 2,293,944 | same readT, more error → worse |
| 1e-9 | 2,114,667 | site budget loss > readT gain |
| 1e-8 | 1,926,951 | worse |

Joint optimum for #688 structure: readout 1e-10 → T=40,715,586,959.262 (no margin);
with 1e-7 ledger margin → 40,715,589,839.36. For #690 structure: 40,700,373,274.38.
For #694 structure: **40,681,133,272.80** (final).

## 3. `1e-2-only` publication is officially supported

- `pr/forshor-submissions/evaluation/rust_v2/export_site_v2.py:204-207, 226-239, 237+`:
  `fan_out_deltas` / `board_delta_set`: a tighter preset the design does not fund is not
  priced; "if any preset is unfunded the board publishes the submission at 1e-2 alone.
  1e-2 is never skipped."
- `evaluation/rust_v2/intake_rust.py:3018-3022` uses the same helper; `_deltas_for_intake_board`
  also skips tighter presets when fixed reservations exceed delta/2.
- Live evidence (snapshot 30fc6ce1): full board has 318 rows at 1e-2 but only 192 at each of
  3e-4/1e-4/1e-6; 126 rows exist **only** at 1e-2 (e.g. `ssenge_sub131` PR#634,
  `gghoryafi_sub52` PR#526, `ssenge_sub92` PR#536, `npdeep_sub27` PR#227).
- Therefore failing tighter presets only drops the extra chart rows; the 1e-2 Full row is
  published and ranked normally.

## 4. Policy digest / collision analysis

- For non-compose boards `policyDigest = CompiledPolicy.policy_digest = sha256_canonical(table_program(policy_json))`
  (`intake_rust.py:2936-2941`, `export_site_v2.py:1285-1286`).
- `table_program` uses only `request.mode` and per-band `threshold/mode/k/operations/pointOrder`
  (`export_site_v2.py:1269-1282`). It does NOT include `submitted` (site eps, readout, sites).
- All 15 currently published windowed rows use request-band thresholds
  `[4096, 4095, 4094, 4093, 4092, 4091]` → all share digest `78426809a00f871b2718c6885e28c164aaee34fa900b26882ff22242dba6dd89`.
- Changing `request.bands[0].threshold` to 4097/4098/4099/4101/4200 keeps the band-dispatch
  keys (`> root=2048` → `root + rank_from_end`) and the explicit tree unchanged: **price is
  bit-identical**. Verified for both #688- and #694-based candidates.
- New digests (computed with the repo's own `export_site_v2.CompiledPolicy`):
  - threshold 4097 → `8d8b941d5cc6af34d95b827de7d565f9b72d28e95869eabbe10662ef41eda4e3` (not published)
  - threshold 4098 → `c60ddedaf601f8e634cd1ec8a09efc98bea53f4c42ac6db7d52a24dfd88f587f` (not published; = PR#692 head `152ef0dd`)
- PR#692 head `152ef0dd` uses threshold 4098, so updating it with `candidate_final_t4098.json`
  keeps the same digest; opening a new PR should use `candidate_final_t4097.json`.

## 5. Cross-site mixing scan (all 16 available windowed policies, fixed eps)

Best site policy per role at the final site_eps (site T per window):

| role | best source | site T | rotations | runner-up |
|---|---|---:|---:|---|
| U1 | PR#694 | 55,941,518.11 | 56,738 | PR#691 55,980,686.70; PR#688 55,982,062.46; PR#690 56,002,404.29 |
| U2 | PR#690/#694 | 9,724,842.52 | 17,855 | PR#688 9,840,084.64; PR#686 9,843,276.64; PR#684 9,856,970.85 |
| U5 | PR#694 | 55,870,194.30 | 56,725 | PR#690 55,931,080.28; PR#688 55,932,486.28; PR#686 55,957,477.97 |

All older rows (#674/#676/#677/#678/#679/#680/#681/#682/#683/#685) are worse on every role.
Final candidate uses U1/U5 from PR#694 and U2 from PR#690 (= PR#694's U2).

## 6. Excluded knobs (measured)

- `lookup.select_swap.swap_bits`: 1 is optimal. sb=2 gives T=30.52B but Q=28,871 →
  Q×T=881.15e12 (worse); sb=0/3/4 worse (Q×T 1013e12 / 1151e12 / 1787e12).
- `runs`: must sum to 2n=4096 bits and windows **158** is the certificate limit
  (`window_count_uncertified` at 161). `12×25 + 146×26` is the unique 158-window 25/26 mix;
  width-27 compensation (14×27+143×26) gives T=43.97B (+2.4B). Narrower widths require more
  windows → refused. So runs are optimal.
- Site `adder`: gidney optimal; cuccaro gives T=41.89B at base eps.
- `exact_widths=false` refused; overflow all-`grow` refused (`shave_node_options`);
  `shifted_add` has no price effect; `synthesis` only `mixed_fallback` accepted.
- Site_eps allocation perturbations (±1%/±2% between roles, swap U1/U5) all worse; proportional
  scaling of the original ratios is the optimum.

## 7. Files

- `candidate_final_t4098.json` / `candidate_final_t4097.json` — **final candidates** (use these).
- `candidate_hybrid_t4097/t4098.json` — earlier #690+PR#691-U1 hybrid, T=40,696,941,894.35 (superseded).
- `candidate_best_690_t4097/t4098.json` — #690-only eps/readout optimal, T=40,700,373,274.38 (superseded).
- `candidate_best.json` — #690-only, threshold 4097, title 86 (superseded).
- `pricer.py`, `optimize_generic.py`, `final_694.py`, `build_hybrid.py`, `mix_all.py`,
  `probe_runs.py`, `scan_readout_steps.py`, `check_files.py`, `check_digest_collision.py`,
  `preset_evidence.py` — scripts to reproduce every number.
- `intel/` — fetched policies `pr_{674,676,677,678,679,680,681,682,683,684,685,686,688,690,691,692,694}_policy.json`.
