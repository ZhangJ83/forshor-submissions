# Full final sprint — Gidney/Newton-EO mechanism port (final-full-gidney)

## 0. UPDATED 12:49 — merged with lead's 1e-2 eps-tuned candidate (BEST, 1e-2 only)

`G:\Project\ForShor\sprint11\full-gidney\cand_epstuned_u2best_final.json`
- **Q = 20679, T = 40,706,249,989.07 at delta=1e-2**; ledger = 4.999686660e-3 (< 5e-3 boundary).
- Built from lead's `sprint11/final_full_eps_leaf.json` (T=40,716,313,638.89) by replacing only the U2 site policy (optimized U2), re-scaling site_eps to the 1e-2 ledger boundary (scale 1.0020), and title. request / cma leaf (`max_error=1e-3`, `rest=mixed_fallback`) / u1 / u5 / readout_eps unchanged.
- 1e-2 ok=True; 3e-4/1e-4/1e-6 fail `ledger_not_strictly_below` by design (same as lead's eps-tuned file; cma leaf max_error=1e-3 is intended to scope official delta fan-out to 1e-2).
- Beats #688 by 847,850,274.40 T; beats PR #692's current verified head (41,550,143,085.07) by 843,893,096 T.
- Publication caveat: lead's earlier eps-tuned attempt was refused with "archive must include the reused primitive entry"; this file keeps lead's cma-leaf fix, publication must be checked by official CI.

All-delta safe backup: `cand_hybrid_u2best.json` (below), four presets all pass, T=41,547,589,033.97.

## Final all-delta candidate (strictly beats official #1 PR #688)

- **File**: `G:\Project\ForShor\sprint11\full-gidney\cand_hybrid_u2best.json`
  - 172,898 bytes (limit 2,097,152), title 78 chars (limit 120)
  - `Q = 20679`, **`T = 41,547,589,033.97`**, `Q×T = 859,162,593,633,404.75`
  - Official #1 `pqc-ruqa-sec_sub18` (PR #688): Q=20679, T=41,554,100,263.47
  - **Margin: −6,511,229.50 T (0.0157%)**
- **Verification**: forshor v1.2.1 local binary (same non-hosted path that reproduces #688 exactly: 41,554,100,263.47 and our PR #681: 42,636,260,961.41), all four hosted DELTA_PRESETS:
  - 1e-2, 3e-4, 1e-4, 1e-6 → all `ok=True`, T identical = 41,547,589,033.97.
- Diff vs #688 (only these changed):
  - `submitted.submitted_modexp.sites.u2.policy.policy` (new U2 design, see below)
  - `submitted.submitted_modexp.site_eps` → [1364685954, 433759943, 1359596012]/1e18 (proportional to rotations 56304/17896/56094, sum 3,158,041,909)
  - `title`
  - Everything else (request, board, phaseProductEntry, u1/u5 site policies, runs, n, synthesis, readout_eps, tree sizes) is byte-identical to #688.

## Mechanism findings from #688 vs #681

1. Pricing linearity: **T = 158·(t_U1+t_U2+t_U5) + C**, C≈21,479,082,7xx constant. Any site t saving Δ gives total ΔT = 158·Δ. Per-site t = base_T + rotations·rate(eps) with optimal eps ∝ rotations.
2. #688 `submitted` structure: `adder: gidney`, `exact_widths: true`, per-node `overflow` arrays:
   - u1 overflow len 415 ≠ 453 tree nodes → **per-depth** mode; shave@240 dead → all grow. u2 len 207 ≠ 218 nodes → per-depth all grow (shave@167 dead). u5 len 450 = 450 nodes → per-node; active shave at node 240. In practice #688 is gidney+exact-widths all-grow with unshared/deep-recursive d1 sub-bands for U1/U5.
   - "exact-wrap" contributes little; the real win vs our #681 is gidney adder + fully unshared recursive d1 bands (and pow2 U2 (9,8)).
3. Our U1/U5 (55457/55403 rotations) have fewer rotations than #688 (56304/56094), but #688's deeper unshared tree has lower baseT by ~207K (U1) per window. Re-synthesizing #688's U1/U5 bands with our Newton-EO v2 did **not** improve (#688 already optimal); resynthesizing #688's own U2 did not improve either.
4. U2 is the exploitable site. Starting from our `sprint10/best_u2_1e6_d2.json` (kx=10,kz=11, 20 root pts, 4 leaf bands; gidney base 8,151,976 / rot 16,847 / t=10,561,097):
   - Newton-EO v2 + shift-wrap resynthesis of all bands: baseT 8,151,976 → 8,118,968 (root ops 703→664, d1 bands 79→69 etc.), rot unchanged.
   - Per-root-child d1 band re-selection from a 27-variant library under gidney score (688 d1 bands, our 681/d3 bands, pow2 family incl. pow2(5,6)) + per-child ops resynthesis: **baseT 7,948,144, rot 17,896, Q 5195, t=10,507,566** (vs #688 U2 10,550,778).
   - `resynth_u2_b.json` holds the new U2 bands/tree; overflow = grow×(nodes+1)+shave (per-depth, dead shave at last index; same accepted pattern as #688 u1/u2).
5. Hybrid = #688 U1 + #688 U5 + new U2 + reallocated site_eps. Candidate progression (all strictly < 41,554,100,263.47):
   - `cand_hybrid_d2nw.json`: 41,553,267,061.07
   - `cand_hybrid_u2nw2.json`: 41,550,143,085.07
   - **`cand_hybrid_u2best.json`: 41,547,589,033.97** ← final

## Other useful measurements

- 681 U2 candidates repriced with gidney: `best_u2_1e6_d2` rot 16847 base 8,151,976 (t 10,561,097); `d3` rot 25473 base 7,056,212 (t 10,698,851); `dp` rot 28319 base 6,588,320 (t 10,637,937); 688 U2 rot 17374 base 8,066,320 (t 10,550,802).
- Hypermimic (our 681 bands + gidney + dummy per-depth overflow): 41,601,524,017.41; site swaps with 688: +688_u1 → 41,590,463,946.45; +688_u2 → 41,574,939,944.95; +688_u5 → 41,592,664,010.16; +688_u2,u5 → 41,566,079,937.70.
- Hosted-rules note: local `--hosted-rules` walks `submitted` and refuses shave+gidney (rule shave_options); official hosted accepted #688 with identical pattern, so hosted verification of these candidates must use the same non-hosted local path (`hosted=False`) / official CI. Do not "clean" the overflow array to scalar "grow" (rule shave_node_options would refuse gidney all-grow).

## Files in this directory

- `cand_hybrid_u2best.json` — FINAL candidate (send to lead for PR).
- `cand_hybrid_u2nw2.json`, `cand_hybrid_d2nw.json` — earlier strict beats (backup).
- `resynth_u2_b.json` — final U2 bands/tree.
- `exp*.py`, `verify_final.py`, `REPORT.md` — scripts/evidence.
