# Current Plan: `ccpp_cap.py` Refactor Backlog

## Effort sizing reference

Informal day-based sizing for open backlog items, using an
engineer-days metric (constructed 2026-10-14 — no pre-existing formal
scale exists in this file; most items only ever carried free-text
effort adjectives). Size bands: XS <2 days, S 2-5, M 5-12, L 12-25,
XL 25-50, XXL 50+.

**Maintain this table whenever backlog items change**: remove a row
when its item resolves (it already gets a one-line resolved-note
elsewhere in this file, per the file's usual convention — don't
duplicate that detail here); add or correct a row when an item is
newly estimated or re-scoped. Treat every estimate here as a rough
planning aid, not a commitment — these are judgment calls, not
measured data, and will drift as items are reassessed.

| ID | Estimate | Size |
|---|---|---|
| `task28-stage5-fanout` | 1-3 days | S |
| `eamxx-suite-coverage-checker` | 1-3 days | S |
| `chost-thread-safety` | 3-6 days | S-M |
| `eamxx-phaseB-deviceptr` | 3-6 days | S-M |
| `dup-scheme-family-gen` | 5-10 days | M |
| `chost-column-major` | 3-5 days (re-scoped 2026-11-24: the chost cap bypasses the row_major conversion; wire it in, then test) | S |
| `cxx-scheme-no-e2e-test` | 5-10 days (open-ended scope) | M |
| `cxx-scheme-annotations` | 8-14 days (+3-5 for the optional `memory_space` derivation from `#pragma acc`; after `cxx-scheme-no-e2e-test`) | M-L |
| `direct-fortran-ingest` | 4-7 days (Python frontend done; left: XML/`ccpp_dsl` path and CMake) | S-M |
| `chost-gpu-memory` | 10-20 days | M-L |
| `suite-state-full-match` | (file's own prior note: "L") | L |
| `dup-meta-shadow-elim` — Stage 2 (full, real corpus) | 18-30 days | L |
| `composite-scheme` — Stage 2 follow-ons (core S2-0..S2-3 resolved; see the `composite-scheme` section and `composite_scheme_plan.md` §11) | umbrella: package caps 2f/2g done (GPU validated by the Kessler gate), default switch deferred; open follow-ons sized in the `composite-*` and `package-cap-*` rows below | -- |
| `package-cap-loop-gpu-sync` | 1-2 days (acc loop syncs done, CHANGELOG.md L14633; left: the OpenMP target equivalent) | XS |
| `package-cap-runtime-loop-count` | 1-3 days (pass the count to the segment as an argument) | XS-S |
| `package-cap-tooling` | 4-8 days (constituents, resolved-vars, scheme I/O capture, variable tracking -- each a separate consumer) | S-M |
| `package-cap-segment-names` | 1-2 days (new segment-naming scheme; regenerate RRTMGP/Kessler package caps) | XS |
| `canonical-error-arg-order` | 2-4 days (small code change; baseline review across all configurations) | S |
| `package-scheme-list-order` | 1-2 days | XS |
| `composite-when-gating` | 2-5 days (plan estimate S) -- deferred by the user, would change RRTMGP's diagnostics history | S |
| `composite-multi-package-scoping` | 6-12 days (needs a multi-package composite suite, e.g. CAM4/QPC4, before the scoping rules can be tested) | M |
| `composite-forloop-index` | 2-4 days (loop index from `forLoop`; then drop RRTMGP's `next_call` hook and subcycle counter) | S |
| `derecho-false-run-pass` | 1-3 days (detection done in the skills and the CIME fork's `cs.status`; fixed upstream in cime6.6.2 (ESMCI/cime#5033, #5063); CAM-SIMA issue #575 asks to update its cime pin) | XS |
| `nlcomp-multitape-duplicate-namelist` | 1-2 days (decide upstream CIME fix vs a CAM-SIMA-side workaround; then a compare run to confirm NLCOMP PASS and that a planted namelist change is caught) | XS |
| `zm-number-concentration-compiler-diffs` | 2-5 days (number concentrations in the zm h1 output and a pairwise cprnc first; multi-step gnu/intel/nvhpc comparison of the number concentrations, DEBUG and NaN-init runs, read ZM's convtran/clamp/floor path for a real defect; decide tolerance or fix with the user) | S |
| `cap-clause-order-nondeterministic` | <1 day (sort `scheme_names` in `gpu_ccpp_cap_pass.py`; check cap_oracle diffs are clean) | XS |
| `mcsp-number-concentration-compiler-diffs` | 1-3 days once `zm-number-concentration-compiler-diffs` is understood (likely the same cause; add the number concentrations to MCSP's h1 output, compare gnu/intel/nvhpc against the intel snapshot, confirm the ZM fix covers it) | XS-S |
| `suites-py-xml-omissions` | <1 day (raise two likely cam5 XML omissions with the atmospheric_physics developers) | XS |
| `suites-py-resync` | 2-4 days (per suite: list every XML scheme added, removed or moved since the Python suites were written, decide its category/parameterization slot, update the Python files, until `verify_py_suites` passes; cam4/cam5/cam7 need it most; then a pkgcap or CCPP_SUITE_DIR=suites-py run of each suite with a test) | S |
| `nvhpc-gpu-build-flags-redesign` | 4-8 days left (core policy committed in ccs_config c65114c/cime d2edebcf3; left: `CRAY_ACCEL_TARGET`, MPAS toggle, per-case Depends copies, post-build check, upstream PRs) | S-M |
| `gpu-acc-file-manifest` | 4-7 days: xdsl-ccpp manifest 1, CAM-SIMA buildlib + ccs_config rule 1-2, scheme-side GPU marking (metadata or suite) 1-2, verify (nvhpc CPU baseline + GPU regression) 1-2; plus upstream review if taken to ccs_config/CAM-SIMA | S-M |
| `cam-sima-build-time` | 1 day to analyze the existing nvhpc/intel measurements, then 3-6 days per lever | S-M |
| `ccpp-opt-small-speedups` | 1-2 days (skip the pre-pipeline verify; the `getAttr`/`_find_loop_upper_bound` hot spots; function-level imports in hot loops) | XS |
| `in-process-pipeline` | 5-10 days (frontend + passes in one process; design for global state, `sys.exit` error paths, CLI-driven tests/goldens) | M |
| `suite-owned-framework-var` | 1-2 days (exclude framework cap variables such as the constituent tendencies from the suite-owned sweep) | XS |
| `cpu-cap-acc-updates` | 1-2 days (emit suite-owned and segment syncs only with `--directive`, or guard them; caps of CPU builds change) | XS |
| `registry-scheme-objects` | ~1 day read-only survey first; then 3-5 days for a suite-aware `metadata_file` filter, or more (unsized) to move scheme objects into package-owned state; both upstream CAM-SIMA changes needing design agreement | S-L |
| `package-shared-state-per-suite` | <1 day (narrow the warning in `package_scope.py`, note at `--verbose 2` otherwise, a unit test) | XS |
| `cam-autogen-repeat-generation` | <1 day (fix and regression test done locally; open the upstream PR) | XS |
| `gpu-ci` | 10-20 days engineering (once a GPU runner is chosen -- the infrastructure decision itself is unquantifiable) | M-L |
| `gpu-conversion-residency` | 2-3 days (remaining: suite-boundary unit conversions with their syncs, kind casts, vertical flips; no CAM-SIMA suite needs them yet) | S |
| `xdsl-upgrade` | 2-5 days, depending on API changes | S-M |
| `constituent-group-entry-host-current` | 1-2 days (flag through `emit_coalesced_updates` and its callers, set by gpu_data_pass from the host cap's group syncs; tests; cap_oracle; GPU regression) | XS |
| `constituent-residency-across-groups` | 2-4 days (audit of the host code between groups; span-based enter/exit in the host cap; tests; cap_oracle; GPU regression; perf run) | S |
| `constituent-residency-from-source` | 3-5 days (classifier: `enter`/`exit data` and phase-level `update` in a scheme's lifecycle routines mean "manages residency"; precedence over the automatic rule; a residency scheme and its metadata; Kessler GPU test) | S |
| `gpu-ddt-deep-copy-residency` | not planned (2026-11-02): schemes move their own derived-type data | -- |
| `gpu-fphystest-pumas` | umbrella, ~1-2 days left (step-7 transfer audit) plus the ESCOMP/PUMAS PR and optional `pumas-proc-rates-allocate-once` | XS-S |
| `gpu-fphystest-rrtmgp` | umbrella: all schemes ported; left the transfer audit (~1-2 days) and the optional flux/gas-concs items | XS-S |
| `pumas-module-props-device` | code done and verified (2026-11-12; branch now also has the contact_freezing race fix and the proc_rates copyout, 2026-12-02); only the ESCOMP/PUMAS PR(s) and review left | XS |
| `pumas-proc-rates-allocate-once` | 1-3 days (lazy allocate in the run or an init dimension, `inout` intent, device copies with the allocation, recapture, CPU/GPU replay and PUMAS GPU test) plus ESCOMP/PUMAS review; first a profile showing it matters | XS-S |
| `pumas-sedimentation-caller-scratch` | 1-2 days (per-queue scratch in micro_pumas_tend, three routine signatures, PUMAS CPU+GPU replays incl. implicit fall, cam5 GPU test) plus ESCOMP/PUMAS review; first a profile showing it matters | XS-S |
| `pumas-refl-single-division-upstream` | <1 day plus PUMAS review (one-file PR, submodule bump) | XS |
| `zm-convr-init-gathered-outputs` | <1 day plus review (6 lines, regression run) | XS |
| `constituents-from-uncalled-tables` | ~1 day (restrict `_collect_constituent_info` to the suite's called schemes; unit test with a called and an uncalled table in one .meta; cap_oracle: only kessler/convection_permitting caps change; FKESSLER SE gnu/intel/nvhpc/GPU back to baseline) | XS |
| `constituent-order-deterministic` | code done 2026-12-02 (uncommitted); left: standalone Fortran test run, cap_oracle, one rebaseline on gnu/intel/nvhpc + GPU (SE answers change once), then a ccpp-framework PR | XS |
| `se-water-vapor-slot-one` | ~0.5 day (look up the water-vapor slot in the 3 diagnostics; turning on `cam_thermo_history` needs a debug run to check) | XS |
| `tempo-nvfortran-pointer-init` | committed (atmos_phys 578c463, TEMPO branch `tempo-set-table-cfgs` d24640f); nvhpc QP_MPASCP builds and runs (xdsl194n, xdsl194gpu); left: gnu/intel answers unchanged, upstream PRs to NCAR/TEMPO and ESCOMP/atmospheric_physics (not sized) | XS |
| `gpu-mpascp-campaign` | umbrella: c26n wrap-up <1 day; tier 1 2-3 days (~30 small schemes + replays + GPU regression); tier 2 = `tempo-gpu-pr40`; tier 3 (MMM packages, ~14k lines) not sized until a perf run picks it or cam5 | M |
| `tempo-gpu-pr40` | after `tempo-nvfortran-pointer-init`: 2-4 days to move the TEMPO submodule to PR #40 (da72bb2, on tempo_v3.1.2), wire `arguments_on_device`/`stride` and the device-data routines into `mp_tempo.F90`, check nvhpc CPU vs gnu/intel and the old CPU path, then QP_MPASCP GPU vs the 24-rank nvhpc CPU baseline; more if the branch needs fixes for bit-for-bit | S |
| `fparser2-std-f2008` | ~0.5-1 day (std="f2008" at the 3 `ParserFactory().create` sites; check walkers that match Fortran2003 node classes, e.g. `Error_Stop_Stmt`, 2008 allocate/do concurrent forms; pytest; cap_oracle diff on all suites must stay identical except the restored residency analysis) | XS |
| `mpas-l58-decomposition-dependence` | 2-4 days to name the scheme (column dump of the 3 cells on rank 18/406 across the post-`sima_state_diagnostics` part of step 9, or a 24/512 rank pair with per-scheme state checks), then an ESCOMP/CAM-SIMA issue and a PE-layout (PEM-style) test proposal; the fix itself is upstream and not sized | S |
| `unproduced-suite-variable-error` | ~0.5-1 day (find where an unproduced, unmatched variable is dropped; error + unit test; cap_oracle on all suites must stay identical) | XS |
| `wv-sat-goffgratch-point-matches-vector` | code done; left: upstream PR (kit ready) and reverting 5 testmod tolerances after CAM regenerates its snapshots | XS |
| `gpu-port-gw-orographic` | cam4 done (CHANGELOG.md L16284); cam7 sources left: 8-15 days (four schemes as column kernels on `gw_drag_prof_column`, their fixer/flux helpers per column, `pint` interfaces, gw_cam7 recapture + replays CPU+GPU, gw_cam7 GPU FPHYStest) | M |
| `gpu-kernel-launch-reduction` | async rollout: batches A, B, C (C with a GPU regression) + one perf pair, ~2-3 days; kernel fusion and the ranks-per-GPU experiment deferred until CAM5/CAM7 physics is on the GPU (user, 2026-11-29) | S |
| `gpu-cap-present-regions` | option 3 only (options 1-2 done 2026-11-20): `default(present)` in the ported schemes, scheme by scheme with replays, after residency is guaranteed; not sized | - |
| `gpu-widen-column-kernels` | 3.5-4.5 days in three pieces, each bit-for-bit and replay-checked: `qneg` collapse(3) + atomic stats (0.5), `diffuse_tracers` columns x constituents (1), McICA KISS jump-ahead (2-3, exhaustive integer unit test first); est. ~0.23 s/day of rank-0 kernel time | S |
| `gpu-async-queues` | idea, not planned: first an nsys gap analysis (idle GPU time inside vs between scheme data regions, scheme entry-region enter/wait/exit counts), ~0.5 day; the work itself depends on option 3 of `gpu-cap-present-regions` | - |
| `gpu-run-local-suite-owned-alloc` | not worth it for speed alone (perf20 ~6 ms/day of enter/exit events + host allocation; perf23 could not see the 2026-11-21 attempt); a correct version must handle zero extents (free and delete at extent 0, or never enter a zero-size array), ~1 day plus a test with an all-night rank; reverted attempt CHANGELOG.md L16799 | S |
| `aerosol-objects-as-scheme-arguments` | decision first (upstream: atmospheric_physics + CAM-SIMA aerosol owners); then ~3-5 days: BAM aerosol data as plain array arguments of `ndrop_bam_ccpp` / `nucleate_ice_ccpp` via an interstitial, recapture, replays; prerequisite for their replays and GPU ports | S |
| `gpu-history-accumulate` | stages 1-2 done and verified (CHANGELOG.md L16939), RRTMGP diagnostics done (L16997); left: commits, full `aux_sima_gpu`, upstream PRs | XS |
| `device-capable-host-routines` | 1-2 days (host-supplied list of device-capable routines as a neutral input; classify dummies passed unmodified only to them as `device_capable`; unit tests; cap_oracle on every diagnostics scheme; also silences the "memory_space = device ... never uses it on the device" warnings on hand-marked pass-through arguments, e.g. 22 for `sima_state_diagnostics_run`) | XS |
| `gpu-dycore-boundary-residency` | deferred until the dycore runs on the GPU; then ~4-6 days (dycore state, derived state, constituents whole-run resident, boundary syncs gone; tracer-data interpolation on the device) | M |
| `rrtmgp-sw-lw-object-lifetimes` | 1-2 days (new `rrtmgp_sw_post` after the SW subcycle, LW allocation moved from `rrtmgp_inputs` to a new `rrtmgp_lw_inputs` before `rrtmgp_lw_cloud_optics`; every suite with RRTMGP plus the Python composite package; GPU+CPU regressions); after perf27 shows where the GPU memory peak is | XS-S |
| `radiation-column-blocking` | design first (~1-2 days: interface loop vs generated package-level column loop); then ~1 week either way plus GPU/CPU regressions; pair with async queues before testing fewer ranks per GPU | S-M |
| `gwd-orographic-kernel-stack` | 1-3 days (find what in `gw_drag_prof_column`'s call chain needs per-thread stack -- callee automatic arrays or spills, `-Minfo`/PTX local-memory per function; restructure; capture replay CPU+GPU; GPU regression; perf `nsys_mem` to confirm the reservation drops) | S |
| `capgen-free-build` | 0.5-1 day (remaining: generated-output identity on all case configurations ~0.5, remove the deprecated `--framework-src-dir` later; then gnu/nvhpc CPU + nvhpc GPU regressions and the examples' ctest) | S |
| `host-caller-device-callee-audit` | 1-2 days (read every direct call from a host scheme to a GPU-ported scheme -- rk_stratiform -> compute_cloud_fraction, clubb -> hb_pbl_dependent_coefficients, kessler driver -- and check each argument the caller changes on the host; fix as in bretherton_park_diff; GPU tests of the affected suites) | XS |
| `gpu-port-bretherton-park` | ~8-12 days (like `zm_convr`): `caleddy` + helpers as per-column routine-seq code with per-column work arrays (bulk), `trbintd` and driver loops, device-to-device calls into the ported diffusion solver; replays (`capture_uw_vdiff`), uw_vdiff GPU subset. replay c13a; CAM5 / vdiff_bretherton_park only (re-sized 2026-11-20, was 10-20 days L) | M |
| `cloud-sedimentation-cfint2-error-column` | <1 day if revisited (store the first failing level per column on the device, pick on the host; rk_stratiform replays CPU+GPU); only if the old message matters | XS |
| `tropopause-find-untested-algorithms` | 1-3 days (a capture or replay that selects analytic, Stobie and WMO through `tropopause_findWithBackup`, or a pFUnit test; then port them like the other five and check CPU and GPU) | XS-S |
| `gpu-fphystest-kessler` | umbrella, ~1-2 days left (step-7 transfer audit) plus optional `dropsonde-cuda-gdb-device-read` | XS-S |
| `cap-oracle-ci` | 3-6 days (committed input fixtures or a CAM-SIMA checkout in CI; a ccpp_framework checkout for `capgen`) | S |
| `cap-oracle-kessler-capgen` | 1-2 days | XS |
| `split-large-generators` | 10-20 days, opportunistic (the five 350-900-line generator functions) | L |
| `py-api-docs-current-style` | 2-4 days (README Python-API section rewrite, `emit_ir` deprecation, in-repo example scripts and the goldens that run them) | S |
| `active-pointer-association` | 4-8 days (pointer wrapper types or typed local pointers, call-site association/nullify, transform temps as targets, the non-optional guard, regenerate var_compat/instances/advection goldens, compile and run the examples) | S-M |
| `example-gpu-build-flags` | 1-2 days (`-acc` for the OpenACC examples, offload flags at link time, `OMP_TARGET_OFFLOAD=MANDATORY`/kernel check in the GPU tests; then fix whatever starts running on the GPU) | XS-S |
| `scheme-io-capture-optional-args` | 2-4 days | S |
| `scheme-io-capture-staleness-check` | 3-6 days | S-M |
| `release-tagging` | 2-4 days (decide the xdsl-ccpp naming with the user; write the tagging skill + agent; dry run on the first candidate state) | S |
| `untested-test-suites` | 2-4 days for rayleigh_friction + dry_adiabatic_adjust (testmods gnu/intel/nvhpc + _gpu, regression, baselines); tropopause_find and convection_permitting later | S |
| `capture-cam-time-coord` | 3-6 days (move the time-coordinate logic `solar_irradiance_data` uses into atmospheric_physics behind `ccpp_io_reader`, current date as an argument; bit-for-bit FPHYStests; capture and replay CPU+GPU) | M |
| `capture-tracer-data` | 2-4 weeks (`tracer_data` into atmospheric_physics with the date as an argument; history output out of the readers or skipped in replays; `gmean` for `prescribe_lower_boundary_conditions`; `string_utils` -> `atmos_phys_string_utils`; bit-for-bit FPHYStests; capture trcdata_bam and cam4, replay CPU+GPU) | M-L |
| `capture-generation-speed` | 1-2 days (profile a capture generation; cache `module_definitions` per root across schemes and/or scan in parallel; check rrtmgp/cam4 capture times) | XS-S |
| `unit-test-scheme-changes` | 1-2 days (review the listed scheme edits once every scheme has a replay; keep, rework or upstream each; perf check with `/cam-sima-perf`) | XS-S |
| `scheme-io-capture-group-replay` | 6-12 days (group-level capture point incl. suite module state, driver with host-cap residency emulation, GPU build and compare; reuses the v1/v2 capture library and tolerance code; not in the Kessler GPU plan) | M |
| `dropsonde-cuda-gdb-device-read` | 6-10 days (1-2 feasibility, 2-3 address table in xdsl-ccpp, 3-5 cuda-gdb read in dropsonde and `compare_captures.py`) | S-M |
| `scheme-io-capture-ctest-automation` | 2-4 days (only the in-repo `examples/` registration is left; the generated driver build exists) | S |
| `scheme-io-capture-generated-stubs` | 2-3 days (imported procedures' interfaces from their source, stub module as IR with error-exit bodies, kinds through the closure, tests) | XS-S |
| `acc-host-written-device-arg` | 1-2 days (classifier: written-in-kernel flag on ACC_HOST arguments; warning when device data elsewhere; tests) | XS |
| `capture-gpu-ddt-output-compare` | <1 day (drop or narrow the GPU-build skip in `capture_driver_ir.py`, update the golden, regenerate and rerun the cam5/pumas GPU replays) | XS |
| `scheme-io-capture-callee-device-args` | 1-2 days (device arguments from the present/copy clauses of the procedures a scheme calls, via the closure's call graph; tests; pumas GPU replay) | XS-S |
| `wv-sat-methods-move` | <1 day plus a coordinated PUMAS PR (`git mv`; `dependencies` paths in PUMAS `micro_pumas_ccpp.meta` and `wv_saturation.meta`, PUMAS submodule bump; cap generation and a CPU snapshot test) | XS |
| `scheme-io-capture-mpi-reach-renames` | 0.5 day (follow USE-renamed procedures in `mpi_reach`, as `module_state_access` does; test; check which captured phases it newly leaves out) | XS |
| `rrtmgp-dry-static-energy-intent-out` | 0.5 day (atmospheric_physics: `intent(inout)` in `.F90` + `.meta`, bit-for-bit; upstream PR) | XS |
| `rrtmgp-intent-out-unassigned` | 1-2 days (atmospheric_physics: ~10 schemes, `intent(inout)` or assign on every path, errmsg/errflg init; bit-for-bit check; upstream PR) | S |
| `suite-cap-first-use-inout` | 0.5-1 day (error, or a suite-owned persistent array, for an argument whose first use in the suite is `inout` with no host variable and no earlier producer; unit test) | XS |
| `rte-byband-net-device` | upstream PR only (local fixes confirmed bit-for-bit, CHANGELOG.md L15933; on hold) | XS |
| `cap-per-scheme-timers` | 1-2 days base (timers around each scheme call and around the cap's own syncs/group data regions in the generated suite caps, as language-neutral ops behind a generator option; host supplies the timer routines, CAM-SIMA `perf_mod`; pytest + FileCheck; cap_oracle; one CPU and one GPU perf run); +2-3 days optional step 2 (OpenACC profiling-interface library attributing in-scheme transfer time and bytes to the current scheme), ~3-5 days total | S |
| `rrtmgp-gpu-data-movement` | umbrella; phases 0-2 done (perf15: `phys_run1` -10.3 s/day). Left, optional: `%fluxes` descriptor copies (follow-up of `rrtmgp-flux-object-residency`, resolved L16997), 2-D sections of `residency-call-args-to-device-callees`, pinned-memory experiment | S |
| `rrtmgp-gas-concs-device-vmr` | likely done (fix in 1b7ae07); 0.5 day to confirm with an nsys byte count | XS |
| `residency-call-args-to-device-callees` | function references and contiguous rank-1 sections done by rule B (2026-11-20, CHANGELOG.md L16629; 8 RRTMGP `.meta` entries dropped); left: 2-D column sections (`p_lay`, `p_lev`, `t_lay` as `x(iCol:iCol2,:)`): 2-4 days (prove the section needs no host temporary, or tell the callee's residency from its source; cap_oracle over all cases, rrtmgp replays, GPU regression) | S |
| `rte-caller-supplied-orientation` | 1-2 days, upstream-only (user 2026-11-17: the interim per-call kernel stays; do it only with an RTE PR) | XS |
| `capture-gpu-poison-host-inputs` | 1-2 days if adopted (driver IR: a host fill after the device copyin of each device-resident input, CMake option, pytest; rrtmgp/cam4/pumas GPU replays to see what it flags) | XS |
| `call-site-arg-rebind` | 4-8 days | S-M |
| `process-split-region` | 15-25 days (CPU only; assumes `process-split-combine-policy` is settled first) | L |
| `process-split-gpu` | 10-20 days (on top of `process-split-region`) | M-L |
| `expr-text-identity-keys` | 1-2 days (structural keys instead of text; same results in the passes that dedupe by them) | XS |
| `eddy-diffusivity-adjustment-gpu-coverage` | 0.5 day plus queue (one capture run with a non-default namelist, CPU and GPU replays) | XS |
| `vertical-diffusion-sponge-layer-gpu-coverage` | 0.5 day plus queue (one capture with `diff_sponge_fac > 0`; could share the eddy-diffusivity one) | XS |
| `generation-error-last` | 0.5 day (xdsl-ccpp stage-error suppression + CAM-SIMA message order, tests) | XS |
| `suite-data-footprint-report` | 2-3 days (walk + classification ~1, sizes/output ~0.5, tests ~1); +1-2 days for the optional fparser2 read/write check | S |
| `eamxx-phaseC-printer` | ~60-150+ days (high uncertainty — no existing analog/technique to build from, unlike every other item above) | XXL |

`hle-vocab-retire` is intentionally not sized — it's blocked on an
external dependency (CAM-SIMA migrating off `horizontal_loop_extent`
upstream), not a schedulable estimate. `process-split-combine-policy` is
likewise not sized — it's a science decision for the physics developers,
not engineering work. `composite-package-caps` is not sized either: 2f/2g are
done, and what remains -- making package caps the default -- is a decision
the user has deferred until more testing; its open gaps are the
`package-cap-*` rows.

Open items only. For the full narrative behind any item (why, how, what was
tried), see the `L<n>` pointer into `CHANGELOG.md` (line
numbers as of the split, 2026-09-29 — will drift as that file is edited; if
a number looks wrong, search for the quoted lead-in text instead, same
convention the archive's own Index already uses). Historical/completed
work — the full six-phase decomposition, Phase 7, every ✅ backlog item, and
the codebase complexity/duplication audit — lives only in the archive now.

**When an item resolves**, move it out of its open-items table/section into
a one-line "Resolved since last verification (`<date>`)" note (see the
examples throughout this file, e.g. `task70-arraysection`/`task71-validate-fir`):
what was done, in a single sentence, plus a `CHANGELOG.md L<n>` pointer.
Do **not** restate the problem, the fix mechanism, bug-by-bug detail, or
test-count verification in that note — all of that belongs in the
`CHANGELOG.md` entry only, which can be as thorough as needed. This file
is a scan of remaining/recently-closed work, not a changelog recap.

Every item below carries a stable ID (a short kebab-case slug in
backticks, e.g. `` `hle-vocab-retire` ``, not a plain integer — integers
were found to reshuffle depending on how the list gets presented/derived).
Where an item already had an established numeric identity elsewhere in the
repo/history (`Task #NN`, `TDB-NNN`), the slug incorporates it (e.g.
`task70-arraysection`). Use these IDs, not position in the list, when
referring to an item across sessions.

**`CPP_BACKLOG.md`** is a priority-ordered subset of this file, filtered
and reordered around the multi-language (C++) support goal specifically —
same stable IDs, kept manually in sync with this file. Check it when
deciding what C++/multi-language work to pick up next; keep both files in
sync when an item on it changes here.

Two corrections found while building this list, where the archive's own
Index table (last updated 2026-08-24) had gone stale relative to its own
later narrative entries:

- **Tier 3 of the complexity/duplication audit (tasks #56-#60,
  `suite_cap.py`/`run_dispatch.py` structural decomposition)** was still
  marked "backlog" in the Index, but all five tasks are in fact RESOLVED
  (archive L6276-L6462, dated 2026-08-19/20). Not carried forward here.
- **Task #65 (broader allocation-dependency model)** was marked a plain
  "📋 Backlog" item in the Index, but its own later re-scoping entry (archive
  L5326-L5350, "honest downgrade after checking each of the 4 items...
  against the current, post-#56/#57 code") found the epic doesn't hold up:
  2 of its 4 sub-items are small, no-design-needed test-coverage tasks; the
  other 2 are deferred indefinitely with no open action. Carried forward
  below in that narrower, corrected form.

## capgen-v1 end-to-end-test capability gaps

| ID | Item | Notes | Archive |
|---|---|---|---|
| `hle-vocab-retire` | Retire the legacy `horizontal_loop_extent` vocabulary — actual code-path deletion | **Re-scoped 2026-09-29: deferred indefinitely, not a schedulable near-term task.** Examples migrated (2026-07-27) and `--legacy-mode` gate added (2026-08-13) already, but the 2026-07-27 premise that the legacy code path was "provably dead for every example" was found false by the 2026-08-24 investigation (real CAM-SIMA still declares `horizontal_loop_extent` directly, e.g. `temp_adjust.meta`/`temp_adjust_scalar.meta`) and reconfirmed by this session's own `/cam-sima-regression` run (`xdsl43g`) against real CAM-SIMA test cases. The code path must be retained for as long as `--legacy-mode` itself is supported — deletion is only safe once CAM-SIMA migrates off `horizontal_loop_extent` upstream, an external dependency this repo can't resolve on its own. `ccpp.py`'s `is_legacy_mode()` gate is still called; not scheduled for removal | L5679 |
| `task28-stage5-fanout` | Stage 5 of task #28: match capgen-v1's `''`/`'all'`-group fan-out call shape exactly | S-M, cosmetic, blocks nothing | L4820 |

**Resolved since last verification (2026-09-29), removed from the list above**:
follow-up items spawned by `constituents_dim` (single-source migration for
`advection`, naming-convention audit) — `examples/advection/CMakeLists.txt`
now links `xdsl_ccpp/framework_src/` directly, and the naming audit landed
via Stage 5 (bare capgen-v1-style names), CHANGELOG.md L4727. `examples/ddthost`
falling behind `examples/capgen` — addressed by PR #104 (prerequisite + both
stages landed, plus two real bugs found and fixed during CI verification: an
uninitialized `cind` read shared with `examples/capgen`, and a missing
`ccpp_register` driver call), CI green, CHANGELOG.md L5616. `horizontal_loop_extent`'s
duplicate chunking code (`suite_cap.py`/`run_dispatch.py`) — unified into
`cap_shared.build_ncol_compute_ops` (Stage 1) and a single CapVar branch in
`_build_array_section_ops` (Stage 3, also fixing a real behavioral divergence
where the legacy branch ignored a failed extra-dimension resolution); full
`pytest` suite green (711 passed, 1 xfailed) and a `/cam-sima-regression`
run (test ID `xdsl43g`, gnu) confirmed 28/31 aux_sima cases pass, 1 known
pre-existing unrelated failure (`F2000_C7`/cam7 `MODEL_BUILD`, tracked
separately), CHANGELOG.md L5850.

## Other flagged issues

| ID | Item | Notes | Archive |
|---|---|---|---|
| `constituents-from-uncalled-tables` | xdsl_ccpp registers advected constituents from every argument table of a scheme .meta file, including routines the suite never calls; after atmos_phys0_34_003 (number-concentration converters added to `state_converters.meta`) the kessler cap registers 5 unused constituents (`nc`, `ni`, `nr`, `ns`, `ng`) and SE FKESSLER loses its water vapor (Q ~1e-12 at step 1; xdsl175g vs 20261202-6d11ccc-gnu) | Found 2026-12-02 (ESCOMP merge sima0_25_004, CAM-SIMA 45ecf41). Cause: `constituent_cap.py` `_collect_constituent_info` (L88) loops over all `props.arg_tables` without the suite filter `host_var_match_pass` already applies. Fix: only tables of schemes in the SDF; unit test; cap_oracle on all suites (only caps of suites using state_converters may change); rerun `tests=outfrq_se_cslam,outfrq_se_cslam_multitape` on all compilers against the 6d11ccc tags. Related, for MPASCP later: the dry/moist filter (L160-185) only knows `_wrt_dry_air`/`_wrt_moist_air_and_condensed_water`, not the new `_in_dry_air`/`_in_moist_air_and_condensed_water` names. Not yet explained: why the extra uninitialized constituents zero Q on SE but not MPAS. With the fix (xdsl176g) cam4 SE F1850_C4/F2000_C4 debug differ from the 6d11ccc baseline by roundoff only: the 3 dropped tracers (graupel, rain, snow) are zero, but the water-species order changed, see `constituent-order-deterministic`. | -- |
| `constituent-order-deterministic` | The order of advected constituents, and with it the order of the thermodynamic water species, is the bucket order of the CCPP constituent hash table; adding or removing any constituent (an aerosol, a volcanic tracer) can reorder the water species and change SE answers by roundoff | Found 2026-12-02 (xdsl176g). `ccp_model_const_table_lock` (`ccpp_framework/src/ccpp_constituent_prop_mod.F90:1343`) numbers constituents by walking the hash table, whose size `ccp_model_const_initialize` derives from the total constituent count. `air_composition_init` builds `thermodynamic_active_species_idx` in constituent order, and SE sums cp, R and the moist pressure thickness over the species in that order (CSLAM GLL slot m = species m). Evidence: with the 3 zero tracers removed, the order of ice/vapor/liquid changed for F1850_C4/F2000_C4 (FAIL baseline) and not for FHIST_C4/QPC4 (PASS); step 0 differs at 1e-16 to 1e-15 (Q, CLDLIQ), T reaches 9e-5 normalized RMS by step 9. The old baselines already had different orders per compset. MPAS reorders its scalars itself (`dyn_mpas_define_scalar`: water vapor first, water species contiguous). Verified 2026-12-02: forcing only the `air_composition` species order (xdsl177g) was not enough, since physics schemes (`geopotential_temp`, `dme_adjust`) sum the water species in constituent-index order; forcing the pre-merge constituent order in `ccp_model_const_table_lock` (xdsl178g, temporary patch, reverted) made F1850_C4/F2000_C4/FHIST_C4 bit-for-bit with 20261202-6d11ccc-gnu and failed only QPC4, whose old order differed, as predicted. Fix (user's choice, 2026-12-02): `ccp_model_const_table_lock` in `xdsl_ccpp/framework_src/ccpp_constituent_prop_mod.F90` numbers constituents in the order they were added (`new_field`, recorded in `added_names`), advected first, instead of hash-bucket order. The generated cap adds the host's water vapor (if no scheme registers it), then the schemes' dynamic constituents, then the suite's static ones (cam4: vapor, liquid, ice), so water vapor comes first for cam4 as in CAM. Test: `tests/fortran/test_ccpp_constituent_order.F90` (standalone, compile line in its header). Left: run it, cap_oracle (caps unchanged; only the framework source), rebaseline gnu/intel/nvhpc + GPU, upstream ccpp-framework PR so capgen builds number the same way. | -- |
| `mpas-l58-decomposition-dependence` | On 58 levels (the MPAS aquaplanet default since sima0_25_004 / CAM-SIMA #567: `pver=58`, `QPC7_mpasa120_L58_cami_c250527.nc` as coordinates), MPAS120 QPC5 answers depend on the MPI decomposition: 24 and 512 ranks differ in the coupler export, so the GPU test (24 ranks) failed against its CPU baseline (512 ranks) | Found 2026-12-02 (xdsl180gpu-xdsl184gpu). Not a GPU bug: GPU and CPU on the same 24 ranks are bit-for-bit (xdsl181gpu/182n/183gpu); CPU 24 vs CPU 512 shows the identical difference. Signature: cam `h1i` bit-for-bit at every step; `cpl.hi` at step 9 differs in 7 export fields (Faxa_rainl/snowl ~1e-9, Sa_tbot/ptem/dens/z/shum 1e-13..1e-11 normalized RMS) in 3 neighbouring cells (10315, 10316, 25835: ~1N, 201-202.5E, at sunset; optimized build: 1 cell, 2638 at 0.2N 205.3E), all on rank 18 (24 ranks) / 406 (512 ranks). So the difference arises after `sima_state_diagnostics` (radiation and the post-radiation schemes before `set_surface_coupling_vars`) or in silent precipitation from PUMAS; suspect a loop bound or gather over a rank's columns (ZM, macrophysics, shortwave daylit gather) that the higher model top exposes. The merge added no reductions and moved no dycore pin. On 32 levels the 24/512 comparison is bit-for-bit (pre-merge xdsl174gpu; xdsl184gpu debug). Workaround: `cam/outfrq_analy_ic_cam5` pinned to `pver = 32`; 58-level coverage kept by `cam/outfrq_analy_ic_cam5_l58` (+`_gpu`), whose nvhpc CPU test runs on the GPU tests' 24-rank layout via include-only `cam/nvhpc_gpu_pe_layout` (also needed for MPASCP/CAM7 GPU tests). Also check `perf_analy_ic_cam5_derecho` (relies on the old 32-level default). Upstream: no CAM-SIMA issue or PR mentions it (searched 2026-12-02); CAM-SIMA has no PE-layout test. | -- |
| `tempo-nvfortran-pointer-init` | QP_MPASCP (convection_permitting) does not compile with nvhpc: atmos_phys's replacement `schemes/tempo/module_mp_tempo_cfgs.F90` (atmos_phys0_34_003) initializes derived-type pointer components to module targets (`character(table_name_len), pointer :: ccn_table_name => ccn_table_name_target`, 4 components), a Fortran 2008 feature nvfortran rejects | Found 2026-12-03 (xdsl188n, both nvhpc builds): `NVFORTRAN-S-0134-Illegal attribute - duplicate pointer` / `S-0034-Syntax error` at module_mp_tempo_cfgs.F90:46-52. Generation was fine; not an xdsl-ccpp issue. gnu and intel accept it (upstream lists QP_MPASCP for gnu/intel only, so nvhpc was never built). Why the construct: TEMPO keeps its `ty_tempo_table_cfgs` instances private (`module_mp_tempo_driver`, `module_mp_tempo_tables`), so atmos_phys swaps in its own cfgs module whose pointers see the namelist table paths set by `set_tempo_table_names`. TEMPO's own cfgs module (v3.1.2 and the GPU PR #40) uses plain `character(len=100)` defaults and compiles with nvfortran. Fix: a small public TEMPO setter (e.g. `tempo_set_table_names`, or an optional table-cfgs argument to `tempo_init`) and plain character components in atmos_phys's copy; needed with any TEMPO version, including PR #40. Rejected: nvhpc-only `#ifdef` fallback to default names (silently ignores namelist paths); copying TEMPO's driver into atmos_phys. **Code done 2026-12-03, committed (atmos_phys 578c463; TEMPO d24640f on branch `tempo-set-table-cfgs`); nvhpc QP_MPASCP builds and runs (xdsl194n, xdsl194gpu, 2026-12-04):** TEMPO submodule (detached at tempo_v3.1.2 2856696) `src/module_mp_tempo_driver.F90` gains public `tempo_set_table_cfgs(table_cfgs)` (copies into the driver's private instance; `module_mp_tempo_tables` is only used by the offline table builder and is not in `mp_tempo.meta`'s dependencies, so left alone); atmos_phys `schemes/tempo/module_mp_tempo_cfgs.F90` has plain `character(100)` components with TEMPO's default names and `set_tempo_table_names` fills an `intent(out) table_cfgs`; `mp_tempo.F90` passes it to `tempo_set_table_cfgs` before `tempo_init`. Same table names reach `tempo_init` as before, so gnu/intel answers should not change. Next: nvhpc QP_MPASCP generate run, gnu/intel compare; upstream PRs (NCAR/TEMPO setter, then atmospheric_physics). Blocks nvhpc CPU and any GPU work on convection_permitting; nvhpc QP_MPASCP testlist entries and the 24-rank layout are in place. | -- |
| `tempo-gpu-pr40` | A GPU (OpenACC) TEMPO exists but is not in any TEMPO tag: NCAR/TEMPO PR #40 (https://github.com/NCAR/TEMPO/pull/40; `Pranay-Reddy-Kommera/TEMPO` branch `pkommera/OpenACC`, da72bb2, NVIDIA) sits directly on tempo_v3.1.2, our pin; PR #57 (draft, `AndersJensen-NOAA/TEMPO` `tempo_gpu`, edaf405) is the same port rebased on ~v3.2.4 | Found 2026-12-03. ~650 `!$acc` lines (main 341, driver 238, aerosols/diags/params/utils/ml the rest), OpenACC only; hybrid-stride tiles (`stride=1` = per-column CPU form), new optional `tempo_run` args `arguments_on_device`, `stride`; device-data helpers (`tempo_run_enter_data`/`exit_data`, `sync_host_fields`/`sync_host_diags`); NVTX ranges (`-DTEMPO_NVTX_RANGES`, `-lnvhpcwrapnvtx`). UIFCW 2026 talk: ~24x H100 vs Sapphire Rapids in the standalone harness. Built with nvfortran but no nvfortran/`-acc` flags committed; no bit-for-bit validation recorded; both PRs unreviewed since 2026-09-28 and behind TEMPO v3.3.0 work (PRs #59-#76). No tagged TEMPO (v3.2.5, v3.3.0-rc.1) has directives; ESCOMP atmospheric_physics main still pins tempo_v3.1.2. API vs v3.1.2: `tempo_init` `tempo_cfgs` intent(inout)->out; `tempo_run` drops `land_input` (CAM-SIMA does not pass it), adds the two optional args; table names still from `ty_tempo_table_cfgs`. Does not touch the cfgs module, so `tempo-nvfortran-pointer-init` comes first. The user fetches the PR ref (no remote git here). Downloaded copies: session scratchpad tempo_gpu/pr40, pr57. | -- |
| `fparser2-std-f2008` | xdsl_ccpp parses Fortran with fparser2's Fortran 2003 grammar, so any source using a Fortran 2008 statement drops out of the device-residency analysis through callees | Found 2026-12-03 generating the convection_permitting suite (QP_MPASCP): "fparser2 failed to parse dependency .../tempo/tempo/src/module_mp_tempo_driver.F90 for device residency through callees: at line 678" -- `error stop 'program aborted'` (also line 698), valid F2008. Checked on the xdsl_ccpp-preprocessed TEMPO driver: std=f2003 fails at 678, std=f2008 parses. Sites: `transforms/module_dependency_resolver.py:496` (the residency scan), `transforms/fparser2_to_meta.py:1199` and `:1314`. Fix in the generator, not TEMPO (`stop` would turn a missing/corrupt table into a normal exit; TEMPO is its own submodule). Deferred so the generator does not change under the xdsl187 baseline builds. | -- |
| `se-water-vapor-slot-one` | Three SE diagnostics assume water vapor is tracer 1, as in CAM; in CAM-SIMA it is wherever the constituent order puts it | Found 2026-12-02. `src/dynamics/se/dycore/prim_advance_mod.F90`: `ixwv = 1` under CSLAM (L1555) and `qdp(:,:,:,1,...)` as vapor (L1635), both energy-budget history inside `#ifdef cam_thermo_history`; there `get_hydrostatic_energy(..., dycore_idx=.true.)` also falls back to `wv_idx`, a physics index. `src/dynamics/se/advect_tend.F90:249`: IOP output `Qdp(...,1,...)` as Q (single-column runs only). Inactive in the regression tests, no answer impact. Fix: look the vapor slot up (`thermodynamic_active_species_idx_dycore` / `wv_idx` mapped to dycore space), or make vapor first via `constituent-order-deterministic`. | -- |
| `unproduced-suite-variable-error` | A scheme argument with no host match and no intent(out) producer in the suite should stop generation with an error; xdsl_ccpp silently generated a cap that passes undeclared variables | Found 2026-11-29: with the 10 RTE-object arguments of rrtmgp_inputs, rrtmgp_sw_mcica_subcol_gen, rrtmgp_lw_cloud_optics and rrtmgp_pre (`gas_concs_sw`, `atm_optics_lw`, `cloud_sw`, `available_gases`, ...) switched to intent(inout) everywhere (an experiment, reverted), cam4_cap.F90 lost their declarations but still passed them to the schemes (cap_oracle on a cam4 GPU case); generation reported nothing, the Fortran compile would have failed. capgen stops with 'no producer'. Wanted: a CcppInputError naming the variable, its standard name and the first scheme using it (the existing host-match / suite-variable classification, not a new pass); unit test with a two-scheme suite where the first use is inout. | -- |
| `suite-state-full-match` | Full capgen-v1 `ccpp_suite_state` match (integer-enum allocatable array + dedicated alloc/dealloc subroutines) | L; was deferred until after task #28 — task #28's Stages 1-4 are now done (archive L6148), so this is unblocked | L6148 |
| `derecho-false-run-pass` | CIME reports `RUN PASS` for CAM runs that aborted; past regression counts were overstated | XS (tooling done; fixed upstream in cime6.6.2; CAM-SIMA #575 to update the pin); found 2026-10-21 (see below) | -- |
| `nlcomp-multitape-duplicate-namelist` | NLCOMP FAILs on every compare run of `FKESSLER se_cslam_multitape` because CIME's namelist parser rejects the repeated `hist_file_config_nl` group, so real namelist changes in that test go unnoticed | XS; found 2026-11-18 (xdsl98; failing since at least xdsl73gpu) | -- |
| `zm-number-concentration-compiler-diffs` | zm FPHYStest on intel differs from the gnu snapshot only in the hydrometeor number concentrations, cloud liquid number by up to 1.4e-6 (relative) -- too large for the user to accept as rounding | S; found 2026-11-09 (xdsl76i); may be a real defect that feeds into other fields later; same pattern in MCSP: `mcsp-number-concentration-compiler-diffs` | -- |
| `cap-clause-order-nondeterministic` | Two generations of the same cam4 inputs order the variables of `!$acc enter data copyin(...)` / `exit data copyout(...)` in `cam_ccpp_cap.F90` differently (`qrl, shfrc` vs `shfrc, qrl`) | XS; found 2026-11-10 (cap_oracle diff, base HEAD = working tree); harmless, but makes cap diffs noisy | -- |
| `mcsp-number-concentration-compiler-diffs` | MCSP FPHYStest on nvhpc differs from its intel snapshot in the hydrometeor number concentrations by up to 5.2e-6 (cloud liquid), while every other field is within 1.2e-11 | XS-S; found 2026-11-10 (xdsl76n rerun at 2.2e-16); same pattern as `zm-number-concentration-compiler-diffs` | -- |
| `suites-py-xml-omissions` | cam5's XML (and its Python copy) likely omits two schemes cam4 and cam7 have | XS; raise with the atmospheric_physics developers | -- |
| `suites-py-resync` | The Python suites (`suites-py/`, `test/test_suites-py/`) no longer match their XML suites: `verify_py_suites` FAILs cam4, cam5, cam7, musica and rrtmgp | S; found 2026-11-18 while copying a cam5 change into suites-py | -- |
| `nvhpc-gpu-build-flags-redesign` | The nvhpc CPU/GPU build setup in `ccs_config`/`cime` is a stack of per-rule patches; each fix has exposed another hidden dependency | M; found 2026-11-04 (s51 CPU/GPU cases); deferred by the user to its own effort | -- |
| `gpu-acc-file-manifest` | Which files get `-acc` is decided by hand-kept lists and a filename wildcard in `Depends.nvhpc`; have the generator and the schemes declare it | S-M; found 2026-11-07 (xdsl66gpu Q-only diffs); part of `nvhpc-gpu-build-flags-redesign` | -- |
| `cam-sima-build-time` | Where CAM-SIMA case build time goes, and cheaper levers than a prebuilt base library | S-M per lever; gnu measured 2026-10-21 (xdsl56g); **repeat for nvhpc** (xdsl56n) | -- |
| `canonical-error-arg-order` | Generated routines take the CCPP error arguments in whatever order and names their first scheme uses | S code, M review (touches nearly every configuration's generated code); found 2026-10-23 (s27b) | -- |
| `package-scheme-list-order` | With package caps, `ccpp_physics_suite_schemes` lists a segment's schemes where the segment first appears, not in call order | S; found 2026-10-23 (s27b, s29a); only affects the order CAM reads scheme namelists | -- |
| `ccpp-opt-small-speedups` | Small `ccpp_opt` speed-ups left after `generator-speed` (under 1 s on cam4 together) | XS; found 2026-10-31 | -- |
| `in-process-pipeline` | Run the frontend and `ccpp_opt` passes in one process: removes the MLIR text round trip (~2 s of cam4's 6.6 s) | M; found 2026-10-31 | -- |
| `suite-owned-framework-var` | The suite cap declares an unused, never-allocated module array for the framework's constituent tendencies (`ptend_q`, microp_aero_bam) and warns about it | XS; found 2026-10-31 | -- |
| `cpu-cap-acc-updates` | CPU builds' suite caps contain unguarded `!$acc update` directives for suite-owned variables (inert, and not merged) | XS; found 2026-10-31 | -- |
| `registry-scheme-objects` | CAM-SIMA's registry pulls scheme-internal Fortran types (RRTMGP) into every build; blocks language-neutral host data for C++/Fortran scheme mixing | S-L; long-term architecture, upstream; discussed 2026-10-31 | -- |
| `package-shared-state-per-suite` | False `shared_state lists 'scheme_name', which is not shared state` warning: a package's `shared_state` is checked against one suite, but describes every suite using the package | XS; found 2026-10-31 (s43a build log, `kessler_test`) | -- |
| `cam-autogen-repeat-generation` | CAM-SIMA's `cam_autogen.py` regenerates the caps at `buildlib` and `case.run` after `buildnml` already did | XS; cause found and fixed locally 2026-10-31 (verified on s39a); upstream PR to ESCOMP/CAM-SIMA `development` pending | -- |

**ID: `xml-unknown-element-silent-drop`. Resolved (2026-10-20)** — `frontend/ccpp_xml.py` now raises `ValueError` for any unhandled suite-XML element (`<time_split>`/`<process_split>`/`<subcol>` or a typo); capgen-v1's own copy of the bug remains upstream.

**ID: `framework-src-resolution-unify`. Resolved (2026-11-28)** -- one bundled list, `framework_src` only (`capgen-free-build` step E); CHANGELOG.md L17538.

**`derecho-false-run-pass`** -- on Derecho, TestStatus says `RUN PASS` for a
CAM run that aborted after writing its first history file. Two causes:
`mpibind` (`/glade/u/apps/opt/mpitools/bin/mpibind`) runs `mpiexec` and then
a cleanup block as its last command, so its exit status is 0 even after
`MPI_Abort(1)`; and for a CAM-only case (`is_comp_standalone()`), CIME's
`_post_run_check` (`cime/CIME/case/case_run.py`) only requires a non-empty
`atm.log`. Found when s25e (package-cap RRTMGP) aborted at nstep 2 with
`RUN PASS`. Done: the `cam-sima-regression` and `cam-sima-rrtmgp` agents now
require `END OF MODEL RUN` in every `atm.log`. Applied retroactively:
xdsl50n 36 RUN PASS / 10 false, xdsl51g and xdsl52g 30 / 1, xdsl54g 30 / 2,
xdsl55n 35 / 9 (so xdsl55n was 26/37, not 35/37). Also done (CAM-SIMA's
`cime` checkout, uncommitted): `cs.status` re-checks every `RUN PASS` against
the newest run's logs and reports FAIL when none contains CIME's own
`TERMINATION_TEXT` (`cs_status.py`, `TestStatus.override_status`, 6 new
pytest tests); TestStatus files are not changed. Open: report `mpibind`'s
exit status to CISL; upstream the `cs.status` change, and fix the
standalone post-run check itself (`_post_run_check`), to ESMCI/cime. The
failures it hid are the five items below; none is new since xdsl50n.

Update 2026-11-24 (backlog review): the `cs.status` TERMINATION_TEXT check is
committed in the fork's cime (ad94e843b, 12f3753bc, 0a9e896ec). Upstream
CAM-SIMA still pins cime6.4.1; #575 should ask for cime6.6.14 or later, which
also fixes `nlcomp-multitape-duplicate-namelist`.

**`nlcomp-multitape-duplicate-namelist`** -- added 2026-11-18. The NLCOMP
phase of `SMS_Ln9.ne3pg3_ne3pg3_mg37.FKESSLER.derecho_nvhpc.cam-outfrq_se_cslam_multitape`
(and its `_gpu` twin) FAILs in every regression run with `compare=`: xdsl73gpu,
78gpu, 91gpu, 94gpu, 95gpu and xdsl98 (CPU) at least; generate-only runs
(xdsl64n, 66n, 96n) show PASS because they do not compare. Cause: the test
writes several history tapes, so CAM-SIMA's `atm_in` legitimately has one
`&hist_file_config_nl` group per tape (three here), and CIME's parser
(`cime/CIME/compare_namelists.py` `_parse_namelists`, the
`Duplicate namelist` `expect`, ~L277) rejects a repeated group. The
exception surfaces in `case_cmpgen_namelists` (`_do_full_nl_comp` ->
`is_namelist_file` assertion) and is recorded as NLCOMP FAIL with a
traceback in TestStatus.log, not a diff. No real difference behind it in
xdsl98: `atm_in` is byte-identical to the `20261117-02ac990-nvhpc`
baseline, `drv_in` MATCHes, `nuopc.runconfig` differs only in case name,
model version, run dir and log timestamps. The harm: the FAIL is ignored
as routine, so a real namelist change in this test would be missed (the
user had not realized it was failing). Options: (a) upstream (ESMCI/cime)
-- let `_parse_namelists` accept repeated groups (Fortran allows reading
the same group several times; compare them as an ordered list per name);
(b) CAM-SIMA side -- give each tape's group a distinct name or one group
with per-tape arrays (changes CAM-SIMA's history namelist format, larger);
(c) interim -- the regression agent's Step 6 compares this test's CaseDocs
itself and reports the result instead of the bare FAIL. (a) looks
cleanest; check whether a newer cime (>= 6.6.2, see
`derecho-false-run-pass`) already handles it. Test: a compare run with
NLCOMP PASS, plus a deliberately changed `atm_in` value to confirm it is
caught.

Update 2026-11-24 (backlog review): fixed upstream: ESMCI/cime 96d7193540
(2026-10-14, "allow comparing multiple nl groups with same name"), first
released in cime6.6.14. Our cime still raises "Duplicate namelist"
(`compare_namelists.py:279`). Remaining work: a cime pin of at least 6.6.14
(fold into CAM-SIMA #575).

**ID: `nvhpc-ncdata-roundoff`. Resolved (confirmed 2026-11-24)** -- tolerance testmod CAM-SIMA a7aecb8; CHANGELOG.md L14828, L15584.

**ID: `pumas-ncdata-diffs`. Resolved (confirmed 2026-11-24)** -- tolerance 2e-9, CAM-SIMA 69930ce; CHANGELOG.md L15017.

**ID: `zm-ncdata-diffs`. Resolved (2026-11-09)** -- by the sima0_25_000 / atmos_phys0_34_000 merge (new CAM7 snapshot, ZM transport of number concentrations); gnu zm passes (xdsl76g). CHANGELOG.md L14741.

**`zm-number-concentration-compiler-diffs`** -- added 2026-11-09. After the
merge the zm FPHYStest passes its physics check on gnu (the snapshot's
compiler, `min_difference = 2e-15`, xdsl76g) but intel (xdsl76i) aborts in
`ncdata_check`, and only on the number concentrations: cloud liquid number
46 points, max 1.4e-6 (relative); rain number 25 points, 2.8e-9; cloud ice
number 5 points, 3.6e-9. T, Q, Z and the other ZM outputs match at 2e-15.
nvhpc (xdsl76n, rerun at 2e-15) differs too, and more: cloud liquid
number 969 points, max 5.2e-6; rain number 1055 points, 1.6e-6; ice number
4.2e-10; snow number 4.8e-11 -- while every other field differs only at
1e-11 to 4e-15 (convective mass flux 1e-11, dT/dt 2e-12, winds ~4e-13, mixing
ratios <=8e-14), the size expected between compilers. So it is not intel
alone: both non-gnu compilers differ from the gnu snapshot, and the number
concentrations differ 5-6 orders of magnitude more than anything else.
ZM's own outputs agree across compilers at rounding level: cprnc of the
step-1 `cam.h1i` files (xdsl76g/76i/76n) gives normalized RMS 1e-13 to
1e-17 for all 31 ZM history fields in every pair (largest DLFZM: intel vs
nvhpc 7.8e-13, gnu vs intel 1.3e-13, gnu vs nvhpc 7.9e-13; gnu and intel
closest). The zm testmod's h1 file has no number concentrations, so the
fields that differ by up to 5.2e-6 could not be compared that way.
First step: add `hist_add_inst_fields;h1: NUMLIQ, NUMRAI, NUMICE, NUMSNO`
(sima_state_diagnostics' constituent diagnostic names; check them) to
`cam/outfrq_zm_derecho/user_nl_cam`, rerun zm on gnu, intel and nvhpc, and
cprnc the number concentrations pairwise: if intel and nvhpc differ from
each other about as much as each does from gnu (1e-6), the path is
sensitive or defective; if intel and nvhpc agree closely, look at what
gnu does differently.
The user considers 1.4e-6 too large to be compiler rounding: it may be a
real defect (e.g. an uninitialized or out-of-range value, a division by a
near-zero denominator, or an order-dependent sum) in the code atmos_phys
#453 added -- `zm_conv_convtran` now transports these number concentrations
(`doconvtran` set in `_init` by standard name), followed by
`clamp_number_concentrations` and `cloud_condensate_floor` -- and one that
would feed into other fields after more steps (number concentrations drive
the microphysics and radiation).
Investigate: run the zm test for more steps on gnu, intel and nvhpc and
compare the number concentrations and T/Q over time (growing or bounded?);
SMS_D runs with NaN/uninitialized-value trapping on all three compilers;
locate the differing points (levels 31-56, near the cloud top/base?) and
trace them through convtran's gather/scatter and the clamp/floor; compare
with CAM's `convtran` for number concentrations. If it is rounding, decide
the tolerance with the user; if a defect, fix upstream (atmospheric_physics).
Meanwhile (decided 2026-11-10): CAM-SIMA's zm and MCSP testmods set
`! cross_compiler_min_difference = 1e-11`, the tolerance every other
cross-compiler physics check uses. The number concentrations exceed it, so
zm (intel, nvhpc) and MCSP (gnu, nvhpc) keep failing their physics check
in every regression -- on purpose, as a reminder that this is open. (The
1e-5 used to generate the 20261109-efc0937-nvhpc baseline was never
committed.) The same differences appear in MCSP against its intel
snapshot: see `mcsp-number-concentration-compiler-diffs`.

Update 2026-11-24 (backlog review): the testmod no longer fails on purpose:
`cross_compiler_min_difference = 1e-5` (CAM-SIMA 3c7ca1c, 2026-11-22), so runs
finish. The cause is still uninvestigated and the h1 output still has no
`NUMLIQ`/`NUMRAI`/`NUMICE`/`NUMSNO`.

**`cap-clause-order-nondeterministic`** -- added 2026-11-10. `cap_oracle
diff --base HEAD` on the xdsl77gpu SE F2000_C4 cam4 case, with no
generator change between base and head, reported `cam_ccpp_cap.F90`
DIFFERENT: the suite-level `!$acc enter data copyin(qrl, shfrc)` (init) and
`exit data copyout(qrl, shfrc)` (final) list the two variables in the
opposite order. Most likely a Python `set` (string hashing is randomized per
process) feeding the clause list of the framework-variable residency in
`ccpp_cap`. Harmless (clause order has no meaning), but a nondeterministic
generator makes every cap diff and oracle run noisy. Fix: sort, or keep
first-seen order; then `cap_oracle diff --base HEAD` should say IDENTICAL.

Update 2026-11-24 (backlog review): root cause found: `gpu_ccpp_cap_pass.py`
(~L553) builds `scheme_names` as a set of strings that
`_analyze_one_suite_residency` iterates; that order reaches `_synthesize_ref`
and the clause order (oracle132: `copyin(shfrc, qrl, lat_rad)`). Fix: sort
`scheme_names`.

**`mcsp-number-concentration-compiler-diffs`** -- added 2026-11-10. The
MCSP FPHYStest (FHIST, ZM with the mesoscale coherent structure
parameterization; snapshot `..._zm_mcsp_snapshot_derecho_intel_after_c20261011.nc`)
on nvhpc, rerun with `min_difference = 2.2e-16` (xdsl76n, atm.log 8136233,
step 1): every field except the number concentrations differs at 4e-16 to
1.2e-11 (T 4.2e-16, mixing ratios <=9.4e-14, winds and their tendencies
<=5e-13, dT/dt 1.9e-12, deep convective mass flux 1.2e-11), but the number
concentrations differ far more: cloud liquid 5.2e-6 (1318 points), rain
8.9e-7, cloud ice 2.0e-9, snow 8.1e-11, graupel 1.0e-12. Cloud liquid
number is off by 5.2e-6 while cloud liquid mass is off by 2.2e-14. This is
the signature of `zm-number-concentration-compiler-diffs` (zm against its
gnu snapshot: nvhpc cloud liquid number 5.2e-6 too), so it is most likely
the same ZM number-concentration transport path (`zm_conv_convtran`,
`clamp_number_concentrations`, `cloud_condensate_floor`); work it as part
of that item, then confirm here: add the number concentrations to MCSP's
h1 output, rerun gnu/intel/nvhpc and check the fix (or the agreed
tolerance) covers MCSP. gnu against the intel snapshot has not been
measured at epsilon yet. The testmod sets
`! cross_compiler_min_difference = 1e-11` (with `include_user_mods` ->
`cross_compiler_check_tolerance`), so MCSP fails on gnu and nvhpc until
this is resolved -- deliberately, as a reminder. Note the Derecho false
pass (`derecho-false-run-pass`): the run aborts in `ncdata_check` but
TestStatus says RUN PASS; check atm.log.

Update 2026-11-24 (backlog review): tolerance now 1e-5 as for zm (CAM-SIMA
3c7ca1c); still depends on `zm-number-concentration-compiler-diffs`.

**ID: `rrtmgp-gpu-partially-present`. Resolved (2026-10-24)** -- `rrtmgp_post` now frees the gas-concentration objects (atmospheric_physics PR #468); GPU RRTMGP pair s34a completes. Trigger is our build config, see `rrtmgp-wrapper-acc-trigger`. CHANGELOG.md L12785.

**ID: `cloud-water-ncdata-diffs`. Resolved (2026-10-28)** -- fixed by `advected-constituent-host-binding`; gnu cloud_water clean in xdsl58g. CHANGELOG.md L12823.

**ID: `advected-constituent-host-binding`. Resolved (2026-10-28, PR #164)** -- advected args are host-cap constituent views, as in original capgen. CHANGELOG.md L12823.

**ID: `rk-top-lev-host-match`. Resolved (2026-10-28)** -- the host cap reads suite argument standard names recorded by the suite cap; rasch_kristjansson and cam4 caps match original capgen. CHANGELOG.md L12925.

**ID: `tendency-view-lookup-silent`. Resolved (2026-10-28)** -- a tendency without its advected constituent is a generation error (as in original capgen); a failed run-time lookup now sets `errflg`. CHANGELOG.md L12900.

**ID: `suites-py-verification`. Resolved (2026-10-24)** -- the Python suites match their XML suites (IR, generated caps, and cam4 bit-for-bit at runtime). CHANGELOG.md L12747.

**`suites-py-xml-omissions`** -- found while writing the Python suites;
they reproduce the XML on purpose. cam5 runs ZM's energy check without
`zm_prepare_flux_for_check_energy`, and the orographic gravity wave source
without `gravity_wave_drag_orographic_diagnostics`; cam4 and cam7 have
both. Likely XML omissions: raise with the atmospheric_physics developers,
and fix the XML and `suites-py/suite_cam5.py` together if confirmed.

Update 2026-11-24 (backlog review): correction: cam7 has
`zm_prepare_flux_for_check_energy` but uses the ridge scheme and has no
`gravity_wave_drag_orographic_diagnostics`; cam4 has both.

**`suites-py-resync`** -- added 2026-11-18. The Python suites' README
promises the same flattened scheme order as the XML (except a few moved
init-only schemes), but `python -m xdsl_ccpp.tools.verify_py_suites
--py-dir suites-py test/test_suites-py --xml-dir suites test/test_suites
--scheme-dir schemes test/test_schemes --import-path suites-py --legacy-mode`
(run from `src/physics/ncar_ccpp`) FAILs 5 of 10: cam4, cam5, cam7, musica,
rrtmgp (adiabatic, held_suarez_1994, kessler, tj2016, kessler_test pass).
The XML changed and the Python copies did not -- most likely the
sima0_25_000 / atmos_phys merges and the `wv_saturation` CCPP-ization.
First mismatch per group (the tool stops at the first one, so there may be
more behind each):
- cam4 `physics_before_coupler` item 0: XML `prescribe_lower_boundary_conditions`
  (Python starts at `prescribe_radiative_gas_concentrations`); run-once
  schemes differ too.
- cam5 `physics_before_coupler` item 1: XML `prescribed_ozone` vs Python
  `prescribed_aerosols` (order); run-once lists differ (XML has
  `wv_saturation`).
- cam7 `physics_before_coupler` item 24: XML `save_core_tend_from_convect_deep`
  vs Python `save_ttend_from_convect_deep`; run-once lists differ
  (`wv_saturation`).
- musica `physics_after_coupler` item 1: XML `musica_ccpp_photolysis` vs
  Python `sima_state_diagnostics`.
- rrtmgp (test suite) `physics_after_coupler` item 1: XML
  `prescribe_radiative_gas_concentrations` vs Python `rrtmgp_pre`.
Not affected: the 2026-11-18 `vertical_diffusion_pressure_coordinates`
change, copied to suites-py the same day (new optional
`Parameterization.inputs` step, set by `uw_bretherton_park`); after it
cam5's `physics_after_coupler` matches. Fix: resync each failing suite
(category/parameterization files, not per-suite scheme lists), rerun the
tool to PASS, then build and run each with a test using the Python suite
(rrtmgp pkgcap; `CCPP_SUITE_DIR=suites-py` for cam4). Consider adding the
tool to CI so the copies cannot drift again silently.

**ID: `generation-error-output`. Resolved (2026-10-31)** -- CHANGELOG.md L13697.

**ID: `rrtmgp-wrapper-acc-trigger`. Obsolete (2026-11-24)** -- ccs_config c65114c compiles only `*_cap.F90` with `-acc`; the `ccpp_*` wrappers build `-noacc` as upstream. Optional nvfortran bug report not filed.

**`nvhpc-gpu-build-flags-redesign`** -- found 2026-11-04. Deferred by the
user: fix it as its own piece of work, and don't add more side patches while
doing other tasks. Which flags a source file gets is decided in several places
that interact through the environment:

Update 2026-11-24 (backlog review): the core policy is committed, not a set of
uncommitted patches: ccs_config c65114c (`-acc` only on GPU_OBJS, `-noacc`
elsewhere, `-Knoieee` for all), cime d2edebcf3 (`-noacc` on GPTL and MPAS C);
`CCPP_CAP_OBJS` and `GPU_SCHEME_MATH_FLAGS` are gone. Left: `CRAY_ACCEL_TARGET`
in derecho `config_machines.xml`, the `MPAS_DYCORE_GPU_OFFLOAD` toggle,
per-case `Depends.nvhpc` copies, a post-build `nm`/`ldd` check.
Update 2026-12-02: the per-library `PUMAS_OBJS` rule (`-O3 -fastsse`) is gone
(ccs_config 6bbdcef, user-approved fix, CHANGELOG.md L17725): host vector math
broke CPU/GPU bit-for-bit. One fewer special case for the redesign; any new
per-library optimization rule for GPU sources must keep scalar math.
- `Depends.nvhpc`: `-acc -gpu=...` on whole object lists (`CCPP_CAP_OBJS` is
  every `.F90` in `bld/atm/obj/ccpp`, including host files with no `!$acc`
  such as `cam_thermo.F90`), `-Knoieee` (`GPU_SCHEME_MATH_FLAGS`) on GPU
  sources, and an explicit `$(ACC_OFF_FLAG)` (`-noacc`) added to every other
  rule;
- `cime`: `-noacc` added by hand to the GPTL Makefile rules and the libmpas C
  compiles; `MPAS_DYCORE_GPU_OFFLOAD` toggles MPAS's own flags;
- the environment: `cuda/12.9` sets `CRAY_ACCEL_TARGET`, which makes the Cray
  wrappers add OpenACC to any compile without an explicit `-acc`/`-noacc`
  (CPU links then fail on `__acc_compiled`), and which the wrapper also needs
  to link MPICH's `libmpi_gtl_cuda` (a GPU executable built without it aborts
  at MPI init). It is now cleared on CPU nvhpc cases only
  (`config_machines.xml`, `gpu_type="none"`);
- per-case copies: `Depends.nvhpc`, `cmake_macros/` and `env_mach_specific.xml`
  are copied at case creation, so a `ccs_config` fix doesn't reach existing
  cases; `--clean-all` also deletes the cached xdsl_ccpp interpreter path
  (`XDSL_CCPP_PYTHON` needed).
Goal: one place that decides, per source file, CPU or GPU flags (and math
flags), with nothing inherited implicitly from the module environment; a
check (e.g. `nm` for `__acc_compiled` in CPU executables, `ldd` for
`libmpi_gtl_cuda` in GPU ones) after each build. All the current patches are
uncommitted in the local `ccs_config` and `cime` checkouts.

**`gpu-acc-file-manifest`** -- found 2026-11-07. In xdsl66gpu, `Depends.nvhpc`
named only the Kessler suite caps in `CCPP_GPU_CAP_OBJS`, so every suite cap
that gained OpenACC directives through a scheme port was compiled `-noacc`.
Its `!$acc update self` before CPU schemes was dropped, and
`sima_state_diagnostics` wrote stale Q to history (Q-only GPU/CPU diffs in
dme_adjust, tj2016_after_coupler, pumas, SE FTJ16). The stopgap (ccs_config,
2026-11-07) takes every `$(EXEROOT)/atm/obj/ccpp/*_cap.F90` by wildcard; it
still depends on that directory, the `_cap` naming, and generation finishing
before make reads `Depends.nvhpc`. `GPU_SCHEME_OBJS` is still a hand-kept list
with the same drift risk. The cam-sima-regression/-test agents now flag any
cap containing `!$acc` that was compiled `-noacc`.
Proposed design: each tool reports what it produced instead of the Makefile
guessing.
- xdsl-ccpp writes a neutral manifest of the generated files it emitted with
  directives (its own output, no host build knowledge), e.g.
  `acc_files.txt` in the ccpp output directory.
- GPU-ported schemes are marked where they are defined (scheme metadata or
  the suite), not in `ccs_config`.
- CAM-SIMA `buildlib` turns both into the per-file `-acc` list (like it writes
  `capture_compile_flags.txt` today); `ccs_config` keeps only the policy
  (listed files `-acc`, everything else `-noacc`).
This also removes the MPAS reason for explicit lists (files are marked by
intent, not by containing `!$acc`).

**ID: `rrtmgp-gpu-cpu-diffs`. Resolved (2026-11-07)** -- nvhpc CPU verification builds compile the GPU rte-rrtmgp kernels (`RRTMGP_KERNELS=accel`, CAM-SIMA); xdsl70gpu 29/29 bit-for-bit vs 20261107-f669d35-nvhpc. CHANGELOG.md L14574.

**`cam-autogen-repeat-generation`** -- CAM-SIMA's
`cime_config/cam_autogen.py` (`generate_physics_suites`) regenerates the caps
when `build_cache.ccpp_mismatch(...)` reports changed inputs, or whenever the
scheme namelist reader is regenerated (`do_gen_nl` sets `do_gen_ccpp`). In
the xdsl56g build logs generation ran at `buildnml`, again at `buildlib` in
22 of 25 cases, and again at `case.run`; a build should generate once. Find
which cache field differs between the calls (inputs, preprocessor string,
`cache_generator`, or the namelist branch), and fix it in CAM-SIMA. Saves
5-9 s per FPHYStest build and ~26 s for cam4 (`cam-sima-build-time`).

Cause (2026-10-31): `ccpp_mismatch` checks `host_files` before the scheme
namelist `.meta` files are appended to that list, and `update_ccpp` then
cached the extended list, so every later check saw a different host-file set
(confirmed on xdsl60g's pumas cache: cached 33, checked 28, the 5 extra are
exactly its `scheme_namelist_meta_file`s). Upstream code (2021, `8f70d97`),
unnoticed because `test_cam_autogen.py` only uses a `FakeBuildCache`. Fixed
locally in CAM-SIMA's `xdsl-ccpp-adapter` checkout (uncommitted): cache the
list as checked (`cache_host_files`), plus a regression test
`test_generate_physics_suites_caches_checked_host_files` (fails on the old
code, passes with the fix). Verified on s39a (gnu pumas): caps generated
once per build, not at `case.run`; an unchanged rebuild does not regenerate
(13 s); editing `qneg_namelist.xml` still regenerates the namelist reader
and the caps. To do: upstream PR to ESCOMP/CAM-SIMA `development` (a branch
with only `cime_config/cam_autogen.py` and
`test/unit/python/test_cam_autogen.py`).

Update 2026-11-24 (backlog review): the fix is committed in the fork (CAM-SIMA
f247416, `cache_host_files`, test in `test_cam_autogen.py`); ESCOMP
`development` lacks it and no PR exists.

**`cam-sima-build-time`** -- measured 2026-10-21 from the xdsl56g (gnu) build
logs and object mtimes, read-only; scripts, README and the gnu result
(`res_xdsl56g_gnu.json`) are in `/glade/derecho/scratch/dennis/Claude.CAM-SIMA/tools/cam_sima_buildtime/`. Fresh-case `case.build` median wall time: FPHYStest
51 s (generation 12, CIME ~9, atm compile span 22, link 5); SE 58 s (compile
36); MPAS kessler 158 s (compile 129, of which ~100 s is MPAS built partly
with `gmake -j 1`); cam4 suites (DEBUG) 120-235 s, generation 53-109 s. The
first case on a sharedlibroot adds 65-100 s (gptl, csm_share, CDEPS).
Rebuilding an existing case takes 35-60 s and recompiles only the ~30
generated/copied objects, nothing in core or the dycore -- so for iterating
on one case the incremental build already acts like a base library.

A prebuilt base library (infrastructure + dycore + unmodified schemes) would
save ~120 of 158 s for MPAS (libmpas has no dependency on generated code) but
only ~5-10 s for FPHYStest/SE: ~50 core modules and 43 of 57 SE dycore modules
transitively `use` per-suite generated modules (`physics_types`,
`cam_ccpp_cap`, `phys_vars_init_check`). Cheaper levers, roughly in order:
- generation runs twice per build (buildnml, then buildlib in 22 of 25 cases
  on a `cam_autogen.py` cache mismatch) and again at `case.run`: fixing the
  mismatch saves 5-9 s (FPHYStest) to ~26 s (cam4) per build
  (`cam-autogen-repeat-generation`);
- xdsl-ccpp generation for the cam4 suites was itself slow (53-109 s);
  now ~6.6 s standalone and once per build (`generator-speed`, resolved;
  `cam-autogen-repeat-generation`);
- MPAS built partly serially: parallelising it recovers much of ~100 s;
- 16 RRTMGP `mo_*.F90` files compile in suites that don't use RRTMGP;
- ~25 unchanged `ccpp_physics/*.F90` utility files are re-copied by every
  generation pass and so recompile on every rebuild;
- for regression suites: build cases in parallel (PBS job, `xargs -P`)
  and skip cases whose generated caps are byte-identical to the last passing
  run -- both outweigh everything above.

**To do: repeat the measurement for nvhpc** (xdsl56n once built). nvhpc
compiles more slowly and adds OpenACC for the GPU cases, so the compile
share -- and with it the case for a base library -- may be larger.

Update 2026-11-24 (backlog review): the nvhpc (and intel) measurements exist
but were never written up: `tools/cam_sima_buildtime/res_xdsl55n_nvhpc.json`,
`res_xdsl56n_nvhpc.json`, `res_xdsl56i_intel.json` (2026-10-22). Left: the
analysis, then the levers.

**`canonical-error-arg-order`** -- a generated group routine's dummy
arguments are collected from its schemes in call order, so its error
arguments take the order and names of the first scheme in that phase.
In kessler_test the reference's `kessler_test_final_physics_before_coupler`
ends `(..., errcode, errmsg)` (from `qneg_final`), while the package-cap
composite's ends `(..., errmsg, errflg)` (from `kessler_state_delete_finalize`),
and `col_start`/`col_end` move position the same way. Not a correctness
problem: scheme calls use keyword arguments, and `cam_ccpp_cap.F90` calls the
group routines positionally but from the same signature, with explicit
interfaces, so a swapped `integer`/`character` pair would fail to compile.
It is noise: any change to which scheme comes first in a phase reorders
the signature and shows up in reference/composite comparisons (s27b
`cam-sima-test` check). Fix: always put the error arguments last, as
`errmsg, errflg` with those names (capgen's convention), in every
generated routine. Changes the generated code of nearly every
configuration, so needs a baseline review.

**`package-scheme-list-order`** -- `cam_ccpp_cap.F90`'s `scheme_list`
(`ccpp_physics_suite_schemes`) takes a segment's schemes from its synthetic
scheme's `segment_schemes`, all at the position of the first segment that
contains them -- often an init-phase segment -- so they move ahead of host
schemes they follow in the suite: in kessler_test, `kessler_update` (in the init
segment with `kessler`) is listed 8th instead of 12th, ahead of
potential_temp_to_temp and the dry_to_wet hooks; in rrtmgp,
`solar_irradiance_data` moves from 14th to 19th. The only consumer is
CAM's `cam_read_ccpp_scheme_namelists` (`runtime_opts.F90`), so only the
order scheme namelists are read in changes; calls run in the right order.
Fix: build the list from the flattened call order of the run phase (the
order the XML suite gives), not from segment positions.

**ID: `generator-speed`. Resolved (2026-10-31)** -- CHANGELOG.md L13651.

**`ccpp-opt-small-speedups`** -- left after `generator-speed` (cam4: 6.6 s,
of which `ccpp_opt` 4.1 s: MLIR parse ~1.2, passes ~1.6 -- `suite_cap`
0.73, `ccpp_cap` 0.36 --, two verifies ~0.6, Fortran print ~0.4, start-up
~0.3). Under 1 s together:
- skip the verify before the pipeline (~0.3 s): it only checks our own
  frontend's output and the final verify still runs; keep it under
  `--verify-each-pass` (tests, CI). A frontend bug would then surface as a
  pass failure, not a verifier error;
- hot spots in the passes (~0.2-0.4 s): 915,000 `ccpp_item.getAttr` calls
  (the same metadata looked up repeatedly), `promotion._find_loop_upper_bound`
  (1,010 calls, high per-call cost), ~200,000 function-level imports run in
  hot loops.
Profile with a scratch `sitecustomize` cProfile hook (see the
`generator-speed` CHANGELOG entry); scale cProfile times by ~0.38 for cam4.

**`cpu-cap-acc-updates`** -- found 2026-10-31 (`gpu-sync-intent-aware`
stage 2). `suitecap/gpu.py` (`_inject_suite_owned_gpu_update`,
`_inject_segment_interface_gpu_update`) calls `emit_coalesced_updates("acc", ...)`
whatever the build's `--directive` is, so the suite (and package) caps of
CPU builds carry `!$acc update self/device(...)` directives for suite-owned
variables: e.g. 17 in the CPU Kessler FPHYStest cap, not inside `#ifdef
USE_GPU` (unlike the same caps' `!$acc declare create`, which is). They are
inert (CPU builds do not compile OpenACC), but noise, and they diverge from
the GPU caps: `merge_adjacent_updates` runs in `generate-gpu-data`, which
CPU builds skip, so these stay unmerged. Fix: emit them only when a
directive is set (and with that directive, so `--directive omp` gets
OpenMP), or guard them like `declare create`; the merge question then goes
away. Changes CPU caps (comments only), so check with cap_oracle and one
CPU Kessler run.

**`registry-scheme-objects`** -- discussed 2026-10-31 (long-term
architecture; an upstream CAM-SIMA change). `src/data/registry.xml` lists
RRTMGP's derived-type metadata (`schemes/rrtmgp/objects/ccpp_{fluxes,
fluxes_byband,gas_concentrations,gas_optics_rrtmgp,optical_props,
source_functions}.meta`) as `metadata_file` entries. `generate_registry`
runs before the suites are known and is suite-independent, so every case
parses them and compiles the RRTMGP sources, Kessler included. Measured on
s38a (GPU Kessler): the objects are in `libatm.a`, but the linker drops
them (no RRTMGP symbol in `cesm.exe`), so there is no executable-size or
memory cost. The costs are compile time and fault isolation: an RRTMGP
change or compiler problem (e.g. the RRTMGP submodule's particle->crystal
rename drifting from `registry.xml`) can fail builds that never call radiation.

Long-term it also matters for mixing C++ and Fortran schemes: the host
registry should hold language-neutral data (arrays, scalars), which the caps
pass to a scheme in either language. A scheme's internal objects held as
Fortran types in the host tie that scheme to Fortran (a C++ RRTMGP could not
use them).

Options:
1. Suite-aware `metadata_file` filter: collect the derived types the
   configured suites use and skip unused `metadata_file` entries and the
   registry variables of those types (`generate_registry_data.py`, build-cache
   ordering in `cam_autogen.py`). A few days, but hides rather than fixes the
   language coupling.
2. Preferred: move scheme-internal objects out of the host registry into
   state the package owns (suite-owned / package-private state, see the
   composite-scheme work), leaving the registry language-neutral.
3. Filtering every registry variable per suite: not worth it (hand-written
   CAM-SIMA code uses registry variables directly).
First step (read-only): find which registry variables have RRTMGP types and
who uses them, to decide whether option 2 is practical. Note that
`generate_init_routines` is already suite-aware (reads only what the suites
need), so the suite information exists, just after the registry step.

Update 2026-11-24 (backlog review): `src/data/registry.xml` also lists
`to_be_ccppized/coords_1d.meta` (L14) besides the six RRTMGP object `.meta`
files (L7-12).

**`package-shared-state-per-suite`** -- found 2026-10-31 in s43a's build
log (`kessler_test` with package caps): `xDSL-ccpp: Warning: Package
'kessler': shared_state lists 'scheme_name', which is not shared state (it
is an output); remove it from the list.` `PackageScope.interface_problems`
(`transforms/package_scope.py`) compares the package's declared
`shared_state` with the directions inferred for the suite being generated.
In `kessler_test` the only outside user of `scheme_name` is `qneg_run`,
which reads it, so it is an output there. But `suites-py/suite_kessler.py`
(`check_energy=True`) adds `check_energy_zero_fluxes_run`, which also
writes it (`name`, intent out): shared state, so removing the declaration
as the warning says would turn generating `kessler` into an error. The
declaration is right; the check sees only one suite. Fix: keep the warning
only for declarations wrong in every suite (the package does not touch the
name, keeps it private, or it is public for another reason: host,
framework, constituent, input); for a name that is an output or input in
this suite, print a note at `--verbose 2` (generation-error-output
conventions). Unit test in the package-scope tests; check that the
kessler_test pkgcap generation no longer warns.

**`suite-owned-framework-var`** -- found 2026-10-31 in the
`generation-error-output` survey. Generating microp_aero_bam prints
`suite_cap.py: UserWarning: xdsl_ccpp: cannot resolve allocation dimensions
for 'ptend_q' (std_name='ccpp_constituent_tendencies', dims=(horizontal_loop_extent,
vertical_layer_dimension, number_of_ccpp_constituents)) during suite-owned var
sweep -- no allocate() will be generated.` The suite cap
(`microp_aero_bam_cap.F90`) declares a module-level `real(kind_phys),
allocatable :: ptend_q(:,:,:)` that is never allocated or used: the run
routine takes `ptend_q` as a dummy argument (shadowing it), and
`cam_ccpp_cap.F90` passes the framework's `lc_const_tend`, which it
allocates. So the result is right (microp_aero_bam runs clean), but the
suite-owned sweep (`suitecap/suite_owned.py`) classifies a framework cap
variable (`FRAMEWORK_STD_NAME_TO_CAP_VAR`, here
`ccpp_constituent_tendencies`) as suite-owned. Exclude framework cap
variables from the sweep; the dead declaration and the warning go away.
Check which other suites declare such arrays (cap_oracle diff shows it).

**ID: `cap-oracle-jobs`. Resolved (2026-10-31)** -- CHANGELOG.md L13697.

**`in-process-pipeline`** -- run the frontend and the `ccpp_opt` passes in
one process. Today `ccpp_dsl` runs the XML frontend and `ccpp_opt` as
subprocesses that hand the module over as MLIR text: the frontend prints it
(~0.7 s with its start-up), `ccpp_opt` parses it back (~1.2 s) and starts a
second interpreter (~0.3 s) -- ~2 s of cam4's 6.6 s, the remaining gap to
original capgen (~5 s). Design questions: the subprocess isolates global
state (e.g. `set_legacy_mode`), keeps error paths that call `sys.exit` from
killing the caller (CAM-SIMA's `cam_autogen.py` runs xdsl_ccpp as a
subprocess partly for this), and is what the tests and FileCheck goldens
drive through `ccpp_opt`'s command line; passes monkeypatched in-process
today have no effect (see the `ccpp_opt` subprocess note). Keep `ccpp_opt`
as a CLI either way.

**Resolved since last verification (2026-10-14), removed from the list
above**: `ccpp-validator-length-check` — new `ccpp_validate_driver` tool
reuses the existing `compare_arg_tables`/`Mismatch` comparator (not new
bespoke logic) to check a driver program's `errmsg`/`errflg` locals against
the CCPP protocol's fixed convention; confirmed it detects
`examples/instances/main.F90`'s known mismatch and nothing else across all
112 example `.F90` files; wired into the existing `tests.yml` CI job (a
sweep test, no new workflow needed) so a future regression is now caught
automatically. CHANGELOG.md L11656.

**Resolved since last verification (2026-10-13), removed from the list
above**: `constituents-dim-runtime-crash` — root cause was a nested,
re-entrant Fortran automatic-finalization cascade in the shared
`ccpp_hash_table.F90` framework module (not `constituents_dim`-specific
code), crashing only under Intel `ifx`; fixed with an explicit iterative
chain walk; full example matrix + `pytest` confirmed no regressions.
CHANGELOG.md L11602.

**Resolved since last verification (2026-10-13), removed from the list
above**: `ci-multi-compiler` — added Intel (every PR/push) and NVIDIA HPC
SDK (manual-trigger-only) CI coverage; PR #133 merged, real CI run
confirmed fully green. CHANGELOG.md L11491.

**Resolved since last verification (2026-10-13), removed from the list
above**: `cmake-configure-regen` — cap generation deferred to build time
via `add_custom_command`; verified via a real local build. CHANGELOG.md L11397.

**Resolved since last verification (2026-10-09), removed from the list
above**: `type-control-gap` — added a real `CONTROL` table type and
migrated all 25 affected `.meta` files; fixed a live host-matching bug
and 2 other real regressions found along the way; confirmed via
`/cam-sima-regression` (`xdsl51g`, gnu). CHANGELOG.md L10610.

**Resolved since last verification (2026-10-09), removed from the list
above**: `table-props-module-name` — `module_name` override now
supported; two latent bugs fixed, `var_compat`'s workaround reverted.
CHANGELOG.md L10474.

**Resolved since last verification (2026-10-09), removed from the list
above**: `dsl-inprocess-api` — `ccppMain.run()` now accepts `options_db`
and returns a `CcppDslResult` instead of `None`; also fixed a
Copilot-flagged normalization bug. CHANGELOG.md L10381.

**Resolved since last verification (2026-10-09), removed from the list
above**: `task70-arraysection` — `ArraySectionOp` consolidated into
`RankReducingSliceOp` and deleted; 3 real bugs found and fixed along the
way (not just a mechanical rename). CHANGELOG.md L10289.

**Resolved since last verification (2026-10-12), removed from the list
above**: `scheme-registered-dimension-gap` — restored real capgen-v1's
`temp_calc_adjust_register`/`dim_inter` chained-interstitial-dimension
shape in `examples/capgen`; the generic mechanism task #30 built already
handled it, zero `xdsl_ccpp/` changes needed. CHANGELOG.md L10841.

**Resolved since last verification (2026-10-12), removed from the list
above**: `nested-suite-module-name-finish` — applied the already-proven
`module_name` fix (`table-props-module-name`) to `examples/nested_suite`,
matching `var_compat`'s own already-landed revert. CHANGELOG.md L10927.

**Resolved since last verification (2026-10-12), removed from the list
above**: `capgen-source-path-untested` — restored `examples/capgen`'s real
`source_path`/`dependencies_path` subdirectory layout
(`source_dir1`/`source_dir2`/`adjust`), matching real capgen-v1 exactly;
also fixed a second, independently-dropped `dependencies_path` on
`temp_adjust.meta` found via regeneration. CHANGELOG.md L10969.

**Resolved since last verification (2026-10-12), removed from the list
above**: `capgen-nested-ddt-dropped` — restored `make_ddt`'s nested-DDT
fields (`ddt2`-sourced `error_maybe` + inline `burma_shave`) and the
`dependencies` key in both `examples/capgen` and `examples/ddthost`;
confirmed pure fixture fidelity, zero generated-output change.
CHANGELOG.md L11055.

**Resolved since last verification (2026-10-12), removed from the list
above**: `task11-omp-thread` item 3 — generalized instance_number's
dispatch-resolution code into a real `CCPP_SCALAR_INDEX_DIMS` table and
added `thread_number`/`number_of_threads` on top. CHANGELOG.md L11105.

**Resolved since last verification (2026-10-12), removed from the list
above**: `task11-omp-thread-rename` — added `number_of_openmp_threads` to
`CCPP_DEPRECATED_STD_NAMES`, matching real capgen-v1's own legacy-mode
mapping. CHANGELOG.md L11245.

**Resolved since last verification (2026-10-13), removed from the list
above**: `cmake-dep-manifest` — CMake now consumes the generator's own
`<dependencies>` datatable section instead of hand-listed source files;
fixed a real relative-path bug along the way; CI-confirmed. CHANGELOG.md
L11272.

**Resolved since last verification (2026-10-08), removed from the list
above**: `task71-validate-fir` — confirmed via direct code read that
`ccpp_validate_source.py --backend flang` is a strict superset of
`ccpp_validate_fir.py` (same `find_flang`/`run_flang`/`fir-to-meta`
extraction, same `compare_modules` comparison — the one apparent
difference, non-scheme `.meta` filtering, turned out to be cosmetic only,
since `compare_modules` itself already silently skips meta-only tables).
Deleted `ccpp_validate_fir.py`; updated `DEVELOPERS.md`'s tool table and
the `ctx_utils.py`/`flang_utils.py`/`ccpp_dsl.py` comments that named it
as one of the original duplication sites. CHANGELOG.md L10192.

**Resolved since last verification (2026-09-29), removed from the list above**:
"Move examples' build system from per-example Makefiles to CMake" — fully
done. Zero Makefiles remain under `examples/`; the repo-wide CMake
migration (root `CMakeLists.txt` + `cmake/xdsl_ccpp_capgen.cmake`,
documented in `README.md`'s "Repo-wide example build" section) replaced
them entirely. `errflg-guard-order` — fixed at the root cause in
`generateSchemeSubroutineCallOps` (`suite_cap.py`), a one-line reorder to
match true SSA def-use order; regenerated and diff-reviewed all 8 affected
`completed_ir` goldens (one more than originally flagged — `var_compat`
was added since), and found the same bug had also been causing a related
indentation glitch in the pretty-printer, fixed as a side effect. Full
suite green: 711 passed, 1 xfailed. CHANGELOG.md L5968.


**Resolved since last verification (2026-10-08), removed from the list
above**: `optionsdb-list-format` — `ccpp_dsl.py`'s and `ccpp_xml.py`'s
own independent `build_options_db_from_args` implementations each
unconditionally called `.split(",")` on `suites`/`scheme_files`/
`host_files`/`preproc_defs`, crashing (`AttributeError`) on a real Python
list instead of accepting it like capgen-v1 does. Confirmed the
downstream pipeline already fully supported native lists (proven by
`ccpp_prebuild.py`'s own direct `options_db` list assignment, bypassing
`build_options_db_from_args` entirely) — the gap was isolated to that one
function. Fixed via a new shared `coerce_list_option()`
(`xdsl_ccpp/util/options_db.py`), used at all 7 call sites: accepts a
comma-joined string (unchanged CLI contract) or a real list/tuple
(passed through). CHANGELOG.md L10241.

## From `capgen_v1_parity_backlog.md` (merged 2026-09-29)

Two workstreams: the `ResolvedVar`/`cam_autogen.py` integration
(Workstreams 1, Stages 0-9, all done) and a DDT-redefinition bug fix
(Workstream 2, resolved). Nearly everything in that doc turned out to
already be done or superseded by this session's own extensive
`/cam-sima-regression` testing — see CHANGELOG.md's merged section for the
full history. No open items remain.

**Resolved since last verification (2026-10-09), removed from the list
above**: `constituent-ddt-stub-unify` — `_generate_constituent_api` now
resolves its DDT stub module names via `ddt_source_module`, fixing a
latent divergence bug. CHANGELOG.md L10554.

**Resolved since last verification (2026-10-08), removed from the list
above**: `ddt-redef-filecheck` — added
`tests/filecheck/examples/end_to_end/ddt-redef-dedup-xml.mlir`, backed by
a new minimal fixture (`tests/filecheck/fixtures/ddt_redef/`) built
specifically to trigger both of `_generate_ccpp_cap_module`'s DDT-use-stub
paths for the same type (`ccpp_constituent_prop_ptr_t`) in one run —
confirmed no existing example reached this shape. Verified as a real
regression guard: fails with the original "Redefinition of symbol" error
when the `shared_seen_host_globals` dedup fix is locally reverted, passes
again once restored. CHANGELOG.md L10129.

**Resolved since last verification (2026-09-29), removed from the list above**:
`camsima-untested-confirm` — checked each of the four distinct "Untested" sub-claims
individually against real evidence rather than closing the group on general confidence. Three
confirmed covered: real production physics suites (`cam4`/`cam7` via real `/cam-sima-regression`
runs, most recently `xdsl43g`), subcycles in an actual CAM-SIMA context (`suite_cam7.xml`'s own
active subcycle blocks, successfully cap-generated), and GPU/`memory_space` directives in an
actual CAM-SIMA context (this session's se_cslam_gpu/kessler_mpas GPU fixes, against real CIME
`nvhpc` builds). One sub-claim, "nested" subcycles specifically, isn't a real gap — no CAM-SIMA
suite today nests one subcycle inside another (checked directly, max depth 1), so it can't be
confirmed or refuted either way. One genuinely narrower gap survives, not tracked as its own
numbered item (no urgency, no current use case): multi-suite builds in an actual CAM-SIMA
context remain untested — every real case's `CAM_CONFIG_OPTS` declares exactly one
`--physics-suites` name, even though both CAM-SIMA's CLI and xdsl_ccpp's generator support more.
CHANGELOG.md L8406.

## Someday-maybe: `NCAR/atmospheric_physics` duplication reduction (merged from `duplication_analysis_summary.md`, 2026-09-29)

Two of the three proposals below remain not scheduled, not started
(unchanged status since first logged 2026-07-19) — real research, no
current commitment to act on it. `dup-meta-shadow-elim`'s Stage 1 is the
exception: started and finished 2026-10-15/16 (see its own entry below).
Full analysis, worked examples, resolved technical risks, and an effort
staging table live in CHANGELOG.md (L8320 onward). Three proposals,
smallest to largest:

- `dup-scheme-family-gen` — **`scheme_family` code generator** (symbolic-tracing templating for
  formula-duplicate Fortran subroutines, e.g. `wet_to_dry_*`/
  `dry_to_wet_*`) — ~320-360 lines eliminable, <1% of the Fortran
  codebase. CHANGELOG.md L8365.
- `dup-suite-composition-dsl` — **Superseded (2026-11-24)** by the Python suites (`suites-py/` categories and parameterizations); drift is tracked as `suites-py-resync`.
- `dup-meta-shadow-elim` — **Eliminate `.meta` as a hand-maintained shadow file** — the big one:
  tag `standard_name`/`units`/etc. directly in Fortran source comments
  (`!$ccpp [name] key = value`), generate `.meta` mechanically. **Stage 1
  (this repo's own `examples/`) is done** — 4 PRs/7 phases merged to
  `main` (#136-#140), two real demonstration examples
  (`threads_nometa`/`advection_nometa`) built, verified via real
  `cmake`/`ctest` builds, and passing in CI; 4 real pre-existing bugs
  found and fixed along the way (none specific to the demo examples
  themselves — all general xdsl_ccpp fixes). CHANGELOG.md L12027. **Stage
  2 (the real `NCAR/atmospheric_physics` corpus, ~36,431 `.meta` lines
  across 182 files — the part that actually delivers this item's
  motivating value) has not been started**; still requires that repo's
  own maintainers' buy-in first, a cross-repo coordination question
  outside this project's unilateral control. CHANGELOG.md L8467
  (original magnitude comparison) through L8577 (original verdict — since
  revised upward for Stage 2 specifically once `dependencies=` extraction
  and GPU-clause variety turned out larger in scope than first estimated;
  see the Stage 1 writeup at L12027 for the corrected numbers).
  Update 2026-11-24 (backlog review): the corpus is now 200 `.meta` files,
  ~39.5k lines; still no `!$ccpp` tags in `ncar_ccpp/schemes`.

**`direct-fortran-ingest`** — a related but distinct, larger item, raised
2026-10-15 while discussing `dup-meta-shadow-elim`'s own scope: let
`ccpp_xdsl`'s real generation pipeline (`ccpp_dsl.py`) ingest annotated
Fortran source directly, making `.meta` an *optional* input rather than
a hard requirement, instead of always generating and still requiring it
(`dup-meta-shadow-elim`'s own scope stops at "stop hand-editing `.meta`"
— it never stops being produced, committed, or consumed, specifically
*so that* real capgen-v1 keeps working against the same schemes). This
item goes further: a scheme using the `!$ccpp`/`!$acc` annotation
convention could skip the `.meta`-generation step and the intermediate
artifact entirely when built with `ccpp_xdsl`.

**Explicit, acknowledged trade-off, not a refinement**: this would break
real capgen-v1 compatibility for any scheme that takes this path — real
capgen-v1 has zero ability to read annotated Fortran at all, confirmed
directly against its own source this session (`ccpp_capgen.py`'s CLI has
no concept of a Fortran-source input; only `.meta`/XML/`--output-root`).
Given this project's stated goal of being an interchangeable alternative
to capgen-v1 (not a wholesale replacement that drops compatibility), this
would need to be an explicit, scheme-by-scheme or build-configuration
opt-in, not a blanket default — and is a strategic/governance decision
(is sacrificing capgen-v1 compatibility ever acceptable, for which
schemes, decided by whom) at least as much as a technical one.

Builds directly on `dup-meta-shadow-elim`'s own `!$ccpp`-tag/`!$acc`-
directive extraction infrastructure (same mechanisms, different
consumer) — its own stated precondition, "not schedulable as its own
independent effort until that work has landed," is now satisfied (Stage
1 merged, L12027). Scoped directly against the real code, 2026-10-17, not
estimated from first principles:

**The real integration point is a single loop**, `xdsl_ccpp/frontend/
ccpp_xml.py`'s own `main()` (around line 751): `for scheme_file in
self.options_db["scheme_files"]: for c in parse_meta_file(scheme_file,
True): ir_ops.append(self.build_meta_ir(c, ...))` — every `--scheme-files`
entry is read as `.meta` text, unconditionally, today. (`ccpp_dsl.py`'s
own `merge_meta_files`, used only in `--py` mode, has the same shape at a
second, less-used call site.) Good news, confirmed directly: `fparser2_
to_meta.build_meta_module_from_source`/`build_meta_module_from_file`
(built across Stage 1) already produce IR using the *same* dialect op
classes (`TablePropertiesOp`/`ArgumentTableOp`/`ArgumentOp`) that
`build_meta_ir` does — this was never a format-translation problem, it's
a routing one. For a `.F90` entry in `--scheme-files`, the ingest path is
structurally just "call `build_meta_module_from_file` instead of
`parse_meta_file`+`build_meta_ir`, append its ops the same way" — sniffing
the file extension in that same loop, not a new CLI flag.

**Three things that aren't free, though:**
1. `dependencies`/`dependencies_path` are real `TablePropertiesOp`
   properties today populated from a `.meta` file's own `dependencies =`
   text line (`ccpp_xml.py` lines ~696-715). An ingested `.F90` has no
   such line — these would need to come from Stage 1's own
   `module_dependency_resolver.resolve_scheme_dependencies()` instead,
   which means `ccpp_xml.py` itself needs a `--root-dir`-equivalent
   option (today only `ccpp_generate_meta.py`, the separate `.meta`-text
   convenience tool, has one).
2. `ccpp_dsl.py`'s `--list-outputs` prediction and the incremental-build
   dependency-file (`.d`) generation (`cmake-dep-manifest`, already
   resolved) both currently assume a scheme's build-relevant source is
   its `.meta` file. A Fortran-ingest scheme's real dependency is the
   `.F90` file itself — CMake-facing tracking needs updating so an edit
   to that file actually triggers a reconfigure/rebuild, not just a
   Python-side concern.
3. The opt-in mechanism itself (not the governance *decision*, which
   stays non-technical and unresolved) — whatever a build declares to
   say "this specific scheme takes the Fortran-ingest path" needs an
   actual flag/config surface once that decision is made.

**Estimate: 6-10 days (M)** — extension of already-built, already-proven
infrastructure (1-3 days: the routing change + `--root-dir`-style
dependency wiring, directly reusing Stage 1's resolver), real but bounded
CMake/build-dependency tracking (2-4 days), the opt-in flag/config
surface once the governance question is answered (1-2 days), and
end-to-end verification against one real migrated example with full CI
(2-3 days). No open technical risk — every piece above has a direct,
already-built analog from Stage 1 to extend, unlike Stage 1 itself at the
time it was first scoped. The only genuinely open question is still the
non-technical one below.

Those three proposals target a different repo (`NCAR/atmospheric_physics`),
not this one -- unlike `direct-fortran-ingest` above, which is squarely
about this repo's own `ccpp_dsl.py`. Section 5's own architecture review
found most of the xdsl_ccpp-side
plumbing this would need (the `fparser2_to_meta.py`
extractor, `ArgumentOp`'s already-optional `standard_name`/`units`/
`memory_space` properties, `ccpp_generate_meta.py`'s stub generation)
already exists. `README.md`'s "Metadata Skeleton Generation" section
links here as a "Future direction" callout.

Update 2026-11-24 (backlog review): done for the Python frontend:
`py_api._load_scheme_file`/`_meta_from_source` take `.F90` scheme files, and
`ccpp_scheme_from_source()` exists (CHANGELOG.md L12613, PR #148). Left: the
XML path (`ccpp_xml.py` ~L844) and `ccpp_dsl.merge_meta_files`, CMake
dependency tracking (examples still generate `.meta` at configure time), and
the capgen-v1 compatibility question.

## chost (C++ host) known limitations — open items

Full detail, resolved-item history, and usage guidance stay in
`multilanguage_limitations.md` (kept standalone — it's live chost usage
reference, not backlog noise). These 3 items are its only open ones as
of 2026-10-07 (11 of its 14 numbered items are now resolved); pointer
entries here so they surface in a backlog sweep too. A 4th item
(`chost-real-width-fallback`), found and resolved the next day, was
tracked here only — never folded into `multilanguage_limitations.md`'s
own numbering, since it was closed before that was needed.

**`chost-rank3-bindc` — RESOLVED 2026-10-07**: the plain `--bind-c` path
(no chost layer) was non-functional for *every* array rank, not just
"rank > 2" as previously scoped here — confirmed via real gfortran
compilation. Fixed by declaring the BIND(C) wrapper's array arguments
with explicit shape + `target` instead of flat assumed-size, resolving
each dimension from a sibling scalar argument already in scope. See
`CHANGELOG.md`'s "`chost-rank3-bindc` resolution" (L9569) for full
detail, including a PR #112 Copilot review round (2 real findings, both
fixed) and real end-to-end gfortran compile verification.

**`chost-identity-collision`/`chost-dim-collision` — RESOLVED 2026-10-07**:
`cpp_interop.py`'s `_chost_build_maps` resolved every chost argument's
identity (`local_to_std`) and dimension shape (`local_to_dim_names`) via
flat, global, unscoped scans across all schemes in the build — the same
collision bug class `chost-rank3-bindc`'s PR #112 review already fixed
once in `run_dispatch.py`. Fixed by scoping the scan to exactly the
schemes feeding one suite-cap function (new `_suite_fn_groups_for`/
`_chost_scan_scheme_phase_args`), keying a genuine collision by each
sibling's own `model_var_name` — precisely what `suite_cap.py`'s own
renaming already assigns it (new `_chost_resolve_scheme_arg_identities`).
Both items fixed in one implementation pass (identical new scoping
infrastructure needed for both), tracked as two separate entries by
deliberate choice. See `CHANGELOG.md`'s
"`chost-identity-collision`/`chost-dim-collision` resolution" (L9700)
for full detail.

- `chost-gpu-memory` — **GPU memory management** — the chost cap is a CPU BIND(C) wrapper; a
  C++ host driving GPU physics is entirely on its own for device-pointer
  placement across the boundary (Kokkos `CudaSpace` invisible to OpenACC,
  no automatic pointer sharing across a BIND(C) call for OpenMP target,
  etc.). Potential fix: an optional `--directive` mode emitting `!$acc
  host_data use_device(...)`/`!$omp target data use_device_ptr(...)` at
  the chost boundary. Medium-High effort. `multilanguage_limitations.md`
  §2. Related: the EAMxx bridge automation proposal's "Phase B — explicit
  device-pointer contract" below (`gpu_pointer_mode = deviceptr`) is a
  more concrete, narrower design for the same underlying gap — a fix
  there would directly resolve this item, not just a similar one.
- `chost-column-major` — **Column-major array layout requirement** — a C++ caller must lay out
  arrays column-major (Fortran order) or get silently wrong physics
  results. **Re-scoped 2026-10-27:** the `array_layout = row_major` host
  `.meta` option already exists (commit `2111339`): the frontends parse
  it, `run_dispatch.py` inserts `RowMajorConvertOp`/`RowMajorWriteBackOp`
  (a Fortran `RESHAPE` in, write-back out) for rank >= 2 arguments, tested
  in `tests/filecheck/examples/end_to_end/array-layout-reshape.mlir`.
  What's still open: (1) no test combines `row_major` with `--bind-c`/the
  chost cap, and `cpp_interop.py` has no row-major handling, so it's
  unconfirmed that a C++ host calling through BIND(C) gets the conversion;
  (2) `RESHAPE` is CPU-only — GPU-resident data still has to arrive
  column-major; (3) a caller passing row-major data while declaring
  column-major can't be detected from raw pointers (document it).
  Verify/test first; it only grows if the chost path needs the conversion
  wired in. `multilanguage_limitations.md` §1.
  Update 2026-11-24 (backlog review): open question (1) answered: the chost cap
  calls the suite-cap functions directly (`cpp_interop.py` ~L1340-1380) and
  bypasses `run_dispatch.py`'s row_major RESHAPE ops. The conversion must be
  wired into the chost path, not only tested.
- `chost-thread-safety` — **Thread safety — `ccpp_suite_state`** — concurrent C++ threads calling
  the chost cap race on the module-level suite-state variable. Safe today
  only because every C++ driver is single-threaded (eight under
  `examples/*/host_cpp/` plus `examples/kessler/host_ftn/driver_kessler_cpp.cpp`,
  checked 2026-10-27). Coordinate with `suite-state-full-match`, which
  rewrites the same variable.
  Low-Medium effort; multi-instance support (see above) is one viable
  fix path, now that its own reference to the removed `--num-instances`
  flag has been corrected. `multilanguage_limitations.md` §6.

**`chost-real-width-fallback` — RESOLVED 2026-10-08**: `cpp_interop.py`'s
`_real_width_from_iso` silently defaulted to 64-bit for any kind it
couldn't resolve via the ISO-name map — including an unresolved
bare-digit kind like `kind = 4` (single precision), since
`suite_kinds.py`'s own `MetaKind` pass deliberately never creates a
`ccpp.kind` entry for a bare-digit kind. Fixed by consulting the
Fortran-side `real_kind_width` (`ccpp_conventions.py`) before falling
back to 64 — note `real_kind_width` returns a byte count (4/8), not a
bit width, so the fix multiplies by 8. Confirmed this path is genuinely
reachable (not made moot by `lang-neutral-expr-ir` Stage 3c's own
Fortran-side `TypeConversions.convert` reclassification): a DDT member's
real width is inferred directly from the member's own raw metadata
`kind` string (`_chost_expand_ddt_arg`), independent of the suite-cap
block-arg MLIR type Stage 3c touches. 4 new unit tests in
`tests/unit/test_cpp_interop_kind_width.py`. See `CHANGELOG.md`'s
"`chost-real-width-fallback` resolution" (L9994) for full detail.

## Fortran host → C++ scheme: no compiled end-to-end test

ID: `cxx-scheme-no-e2e-test`

From `multilanguage_plan.md` (kept standalone as design-background
reference; its main C++-host/Fortran-scheme plan, Phases 1-7, is fully
implemented). This is the *orthogonal* direction — a Fortran host calling
a C++ scheme implementation through a CCPP-generated suite cap. The cap
generator side is done and verified (`language = c++` on a scheme's
table-properties block correctly emits a `BIND(C)` interface block
instead of a plain `use` statement — confirmed via 3 FileCheck tests,
`tests/filecheck/examples/{frontend,completed_ir,end_to_end}/language*-py.mlir`).

**What's missing**: a real C++ scheme implementation with `extern "C"`
entry points to compile and link against, and a compiled end-to-end test
(Makefile/CTest) verifying ABI correctness and numerical results — only
static `.meta`/`.xml` FileCheck fixtures exist today
(`tests/filecheck/examples/language_cxx/`), confirmed still true
2026-09-29 (no such compiled test or example found anywhere in the
repo). Not scoped/estimated in the source doc.

Update 2026-11-24 (backlog review): re-confirmed: no compiled C++ scheme test;
the end_to_end fixtures are `language-cxx-interface-{py,xml}.mlir`.

## C++ scheme source annotations (a `!$ccpp` equivalent)

ID: `cxx-scheme-annotations` (added 2026-10-27)

A Fortran scheme can carry its CCPP metadata as `!$ccpp [name] key = value`
comment tags beside its declarations (`examples/advection_nometa`), and
`ccpp_generate_meta` / `py_api.ccpp_scheme_from_source` derive the `.meta`
from it via `fparser2_to_meta.py`; `memory_space = device` is derived from
the routine's own `!$acc present(...)` clauses. A C++ scheme
(`language = c++`) has no equivalent, so it always needs a hand-written
`.meta` — the duplication `dup-meta-shadow-elim`/`direct-fortran-ingest`
remove for Fortran stays for C++.

**Scope:**
1. **Annotation convention** (1-2 days): a comment form parallel to the
   Fortran one, e.g. `// $ccpp [name] key = value` beside each
   `extern "C"` entry point's parameters (comments survive any compiler and
   need no macros or attributes). Decide it with the C++ developers.
2. **Extractor** (3-5 days): parse `extern "C"` entry points and their
   parameters into the same `ArgumentTableOp`/`ArgumentOp` IR
   `fparser2_to_meta.py` produces, so `ccpp_generate_meta`'s
   `meta_from_module` writer is reused unchanged. Parser choice is the main
   decision: libclang (`clang.cindex`, accurate, new optional dependency —
   not installed here today) vs a restricted hand-written parser limited to
   the C-compatible subset an `extern "C"` signature allows.
3. **Type mapping** (1-2 days): C types to CCPP type/kind via
   `cpp_interop.py`'s existing Fortran↔C kind map in reverse
   (`double` → `real`/`kind_phys`, `int` → `integer`, `bool`/`int` →
   `logical`, `char*` + length → `character`). C source carries less than
   Fortran: a pointer has no rank and `const T*` only proves `intent(in)`,
   so `dim_names` and `intent` (`out` vs `inout`) must be tagged explicitly
   where Fortran infers them.
4. **Integration** (1-2 days): accept `.cpp`/`.cc`/`.hpp`/`.h` in
   `ccpp_generate_meta` and `py_api._load_scheme_file` (today it checks for
   `.f90`/`.f` only), setting `language = c++` automatically.
5. **Tests and example** (2-3 days): unit tests for the extractor, plus a
   tagged C++ twin of the `cxx-scheme-no-e2e-test` scheme whose generated
   `.meta` must match the hand-written one.
6. **Optional — `memory_space` derivation** (+3-5 days): derive
   `memory_space = device` from `#pragma acc ... present(...)`/`deviceptr(...)`
   in the scheme body, as the Fortran extractor does from `!$acc`. Kokkos
   schemes have no pragma to read and would need an explicit tag.

**Estimate:** 8-14 days (M-L), plus 3-5 for item 6.

**Dependencies:** do `cxx-scheme-no-e2e-test` first — it supplies the real
`extern "C"` scheme to annotate and a compiled test proving the generated
`.meta` is correct. Mirror `acc-derive-memory-space`'s Fortran classifier
(`fparser2_to_meta._classify_acc_residency`, device/either, done
2026-11-02) for the pragmas, and coordinate with
`direct-fortran-ingest`, whose design should allow C++ sources too.

## Someday-maybe: EAMxx bridge automation (merged from `EAMxx/EAMxx-bridge-automation.md`, 2026-09-29)

ID: `eamxx-bridge-automation`

A design proposal (2026-07-29/08-06), not a record of work done — nothing
in it has been implemented, confirmed against current source (no
`variant` metadata tag, no `gpu_pointer_mode` property, no suite-coverage
checker script anywhere in `xdsl_ccpp/`). Full proposal lives in
CHANGELOG.md ("EAMxx bridge automation design proposal", ~L8764). Addresses: given both CPU and GPU (OpenACC)
Fortran variants of a scheme, how would xdsl-ccpp generate a real C++
host's *entire* bridge, not just the Fortran cap layer — motivated by
`EAMxx/kessler-README.md`'s real downstream integration (a different
repo, kept here as reference, not tracked as this repo's own backlog).
Three phases, recommended in this order:

- `eamxx-phaseA-variant-tag` — **Obsolete (2026-11-24)**: the CPU/GPU signature split exists only in the external GPU_ports tree; our schemes are single-source with `!$acc` and RRTMGP's `accel/` kernels are paired by `module_dependency_resolver.accel_variant_pair`.
- `eamxx-phaseB-deviceptr` — **Phase B — explicit device-pointer contract** (small): a
  `gpu_pointer_mode = deviceptr` host-meta property so `cpp_interop.py`
  knows to pass GPU pointers straight through with zero data-staging
  directives, instead of silently assuming the scheme's own directives
  happen to do the right thing. CHANGELOG.md "Phase B -- Make the chost cap's device-pointer contract explicit" (~L8826). Related: this is a
  concrete design for the "chost (C++ host) known limitations" section's
  "GPU memory management" item above — implementing this would directly
  close that gap.
- `eamxx-phaseC-printer` — **Phase C — a new "EAMxx AtmosphereProcess" printer** (large, an order
  of magnitude more effort than A+B): generate the whole C++
  `AtmosphereProcess` class, not just the BIND(C) layer. Needs genuinely
  new EAMxx-specific metadata vocabulary (Field-Manager registration,
  `FieldLayout` tags, buffer-manager/Kokkos-View integration) with no
  existing analog in the tool. Some pieces (QA-check bounds,
  energy-fixer bookkeeping) should stay permanently hand-written even if
  built. CHANGELOG.md "Phase C -- A new EAMxx AtmosphereProcess printer" (~L8843).

`eamxx-suite-coverage-checker` — A cheaper, high-value piece of tooling identified independent of the
three phases: a "suite-coverage checker" script diffing a real suite
XML's scheme list against a hand-written bridge's own tracking comments,
flagging any scheme with no corresponding comment — needs no generator
changes at all, would have mechanically caught a real silent gap found
during this analysis. CHANGELOG.md's merged section, "A cheaper,
higher-value piece of tooling."

## Someday-maybe: scheme I/O capture + generated per-scheme unit tests

ID: `scheme-io-capture`. **v1 resolved (2026-10-17, PRs #141/#142/#143,
merged to `main`)** — opt-in `--capture-scheme`/`--capture-test-driver-dir`
capability, runtime Fortran capture library, and a generated
scheme-scoped test driver, real-verified end-to-end against
`examples/kessler` (CPU/gfortran). CHANGELOG.md L12255. Original design
proposal: CHANGELOG.md L11731. Follow-on work is tracked under its own
IDs below, not bundled here — see the sizing table at the top of this
file for the full list.

**ID: `scheme-io-capture-netcdf`. Resolved (2026-11-01).** CHANGELOG.md L13800.

**ID: `scheme-io-capture-gpu-residency`. Resolved (2026-10-18, PR #146).** CHANGELOG.md L12524.

**ID: `scheme-io-capture-gpu-verify`. Resolved (2026-10-18)** — real
`nvfortran -acc` run on an A100, confirmed with `nsys` (real
`cuLaunchKernel`/memcpy activity, not a host fallback). CHANGELOG.md L12524.

**ID: `scheme-io-capture-ctest-automation`. v2 follow-on: full CMake/ctest
automation.** Mostly done 2026-11-01 (CHANGELOG.md L13800): the generator
writes a CMake build and ctest tests for the drivers it writes. Left: the
in-repo registration below (an `examples/kessler` capture-and-replay test).
Already noted in this
session's own planning as explicitly out of v1 scope, recorded here so
it isn't lost to a plan file outside this repo: configure-time
test-driver-filename prediction (mirroring `--list-outputs`/
`predict_output_filenames()`'s existing pattern), a static `add_test()`
with a `DEPENDS` ordering between a "produce fixture" test and a
"consume fixture" test, and an opt-in `examples/kessler/CMakeLists.txt`
cache var. Confirmed this repo has zero precedent for a
dynamically-registered CMake test today — every `add_test()` is
currently static — so this is genuinely new ground, not a quick
extension of something already there.

**ID: `scheme-io-capture-fixture-storage`. Resolved (2026-11-01).** CHANGELOG.md L13800.

**ID: `scheme-io-capture-multi-timestep`. Resolved (2026-10-18, PR #145).** CHANGELOG.md L12473.

**ID: `scheme-io-capture-compare-diagnostics`. Resolved (2026-10-18, PR #145).** CHANGELOG.md L12473.

**ID: `scheme-io-capture-tolerance-config`. Resolved (2026-10-18, PR #145
+ a runtime-override follow-up).** CHANGELOG.md L12473.

**ID: `scheme-io-capture-staleness-check`. v2 follow-on: fixture/signature
staleness detection.** A captured
`.ccppcap` file carries no version stamp tying it to the scheme's
argument list (names/types/ranks) as it existed at capture time. If a
scheme's signature changes later (a renamed/retyped/added argument) and
the fixture isn't regenerated, today's shape-mismatch reporting in
`ccpp_capture_read_*` would surface *something* wrong but not clearly
say "this fixture predates the current scheme signature" -- worth a
clearer, purpose-built error for this specific, likely-common case.

**ID: `scheme-io-capture-multi-call-site`. Obsolete (2026-11-24)** -- drivers keep the first call site's parameters and capture files are numbered per table across call sites; `rrtmgp_constituents`/`rrtmgp_subcycle` (two cam4 call sites) replay CPU and GPU.

**ID: `scheme-io-capture-host-module-schemes`. Resolved (2026-11-06, PR #200).** CHANGELOG.md L14272.

**ID: `scheme-io-capture-rte-kernel-variants`. Resolved (2026-11-06, PR #201).** CHANGELOG.md L14333.

**ID: `scheme-io-capture-new-tests`. Resolved (confirmed 2026-11-24)** -- all six captures exist (c08a-c, c09b-c, c18b); CHANGELOG.md L15621, L16479, L16900. Remaining gaps are their own items (`aerosol-objects-as-scheme-arguments`, `capture-tracer-data`, `capture-cam-time-coord`).

**ID: `release-tagging`. A coordinated tag scheme across our repositories,
and a skill/agent the user runs to tag a tested state.** Added 2026-11-09.
Results are identified today by date-hash baseline names
(`20261109-efc0937-nvhpc`) and commit lists in perf files, across five
repositories (CAM-SIMA, atmospheric_physics, ccs_config and cime -- pinned by
CAM-SIMA -- and xdsl-ccpp, which is not a submodule).
Agreed so far (user, 2026-11-09): the upstream tag as the base plus our own
counter, `sima0_25_000-xdsl01`, `-xdsl02`, ... for the CAM-SIMA fork and
`atmos_phys0_34_000-xdsl01` for the atmospheric_physics fork (not
`simax0_25_000`: no room for our increments between upstream tags, and it
would collide with upstream's patch numbers); baselines could then be named
after the tag (`sima0_25_000-xdsl01-nvhpc`).
Open: the xdsl-ccpp naming (same name as CAM-SIMA, its own version, or the
commit recorded in the CAM-SIMA tag message) -- the user's decision, to be
coordinated across all repositories.
Then a skill (thin trigger) + agent (the procedure), run by the user when
they decide a state is a release point -- NOT part of /cam-sima-regression:
check every repository is clean and pushed and CAM-SIMA's submodule pointers
match the checkouts; find the regressions that passed at exactly these
commits (gnu, intel, nvhpc CPU baseline, nvhpc GPU compare) and show any
missing; propose the next tag name and an annotated message listing every
repository's commit, the baseline tag and the regression IDs; print the
`git tag -a` / `git push origin <tag>` commands for the user to run (lines
under 100 characters; the agent never tags or pushes). First candidate:
the sima0_25_000 merge once xdsl76n and its GPU compare pass and
`post-merge-generation-fixes` is merged.

Update 2026-11-24 (backlog review): the "first candidate" condition is
outdated: `post-merge-generation-fixes` merged (#207/#208).

**ID: `gpu-tests-without-device-code`. Resolved (confirmed 2026-11-24)** -- cloud_water ported (CHANGELOG.md L16464), trcdata_bam via `tropopause_find`, microp_aero_bam runs six device schemes; only `ndrop_bam_ccpp`/`nucleate_ice_ccpp` are left (`aerosol-objects-as-scheme-arguments`).

**ID: `untested-test-suites`. atmospheric_physics test suites no CAM-SIMA
test runs.** Added 2026-11-09. Of the 23 suites in
`src/physics/ncar_ccpp/test/test_suites/`, 18 have an FPHYStest testmod
(all run, with nvhpc and `_gpu` versions); five have none:
- `rayleigh_friction` (`rayleigh_friction`, its diagnostics, updaters): a
  snapshot exists, `cam_ne3pg3_rayleighfriction_snapshot_derecho_gnu_*_c20241210.nc`
  (/glade/campaign/cesm/amwg/soft_eng/sima_baselines/cam_sima_test_snapshots).
  Add `cam/outfrq_rayleigh_friction_derecho` like the other FPHYStests
  (gnu, intel, nvhpc; `cross_compiler_check_tolerance`) and its `_gpu`
  testmod. `rayleigh_friction` is not ported: small, a natural first GPU
  port for the test.
- `dry_adiabatic_adjust` (`dadadj` + updaters): `dadadj` is already ported
  and verified on the GPU in cam4; a dedicated test covers it alone. Its
  snapshot is a different setup,
  `cam_dry_adiabatic_adjust_SMS_Ln9_P1.ne5_ne5_mg37.QPC5HIST_gnu_*.nc`
  (ne5, QPC5HIST), so the testmod needs that grid and probably upstream's
  original settings (ask the atmospheric_physics developers how it was run).
- `tropopause_find` (`tropopause_find`, `tropopause_diagnostics`, `qneg`):
  no snapshot found; would need one from CAM. Pairs with
  `gpu-port-tropopause-find` (port done 2026-11-10). Later.
- `convection_permitting` (99 schemes): not an FPHYStest -- the physics of
  compset `CAM%MPASCP` (MPAS convection-permitting, analytic IC,
  `config_component.xml`); a later full-model regression or perf target.
- `file_io_test`: a test of the CCPP file-I/O interface
  (`test/test_schemes/file_io_test`); low value for us.
Then: new gnu/intel/nvhpc baselines include them; the regression agent's
expected counts change.

**ID: `scheme-io-capture-share-code`. Resolved (2026-11-06, PR #201).** CHANGELOG.md L14333.

**ID: `scheme-io-capture-generated-stubs`. Generate interface stubs for
modules a capture driver cannot build.** Added 2026-11-06 (from
`scheme-io-capture-share-code`). Utility modules that do nothing a replay
needs (logging, abort, I/O) block drivers when they cannot be built
standalone: CESM's `shr_log_mod`/`shr_sys_mod` need ESMF. For now the
capture support library has hand-written stand-ins
(`framework_src/capture_stubs/`) for the two procedures the physics
uses (`shr_log_errMsg`, `shr_sys_abort`, both only from
`to_be_ccppized/linear_1d_operators.F90`). Revisit if more such modules
block drivers: generate a stub module from the real source, holding
only the names the scheme's files import, with their real interfaces
(dummy-argument declarations), each procedure ending the replay with a
message; built as IR (functions with typed arguments and an error-exit
body) and printed by the Fortran printer. Runs only at generation and
reads a few declarations, so it costs no build time. Candidates:
`interpolate_data` (5 rrtmgp schemes) if they do not call it in the
replayed phases, `shr_infnan_mod`/`shr_assert_mod` (`.F90.in` templates
CESM generates at build time).

Update 2026-11-24 (backlog review): the `interpolate_data` candidate is gone
(`capture-interpolate-data` resolved).

**ID: `scheme-io-capture-module-state-setup`. Resolved (2026-11-06, PR #202).** CHANGELOG.md L14397.

**ID: `scheme-io-capture-callee-device-args`. A GPU replay misses device
data the scheme's callees require.** Added 2026-11-06 (from
`scheme-io-capture-module-state-setup`). `test_pumas_post_main` passes
on CPU but stops on GPU (c03d): `data in PRESENT clause was not found on
device: name=qic(:vlen)` in `micro_pumas_utils.F90`,
`size_dist_param_basic_vect`. `pumas_post_main_run` has no OpenACC of
its own; the driver's device arguments come from the entry point's own
directives (`acc-derive-memory-space` rule (a)), not from the
procedures it calls, while in the model the cap's data region already
holds them. Wanted: also take the `present`/`copy` clauses of the
procedures the scheme reaches (the closure's call graph, as
`mpi_reach`/`module_state_access` follow it), mapped back to the
entry point's arguments.
Note 2026-11-08: generation now does one level of this for entry points
with no OpenACC of their own (`fparser2_to_meta.apply_callee_residency`,
callees in the same file or the `.meta` `dependencies`; CHANGELOG
`acc-copy-residency`), and the capture driver takes its device arguments
from the same classification. Check whether that already fixes
`test_pumas_post_main`; what is left here is callees more than one level
down (`size_dist_param_basic_vect` is reached through other routines) and
calls through the closure's call graph rather than `dependencies`.

Update 2026-11-24 (backlog review): the motivating failure is gone
(`pumas_post_main` ported, GPU replay 8/8, CHANGELOG.md L15030-15066) and
one-level `apply_callee_residency` exists (`fparser2_to_meta.py`). Deeper
callees are not handled, but no replay fails because of it today.

**ID: `capture-gpu-ddt-output-compare`. GPU replays skip derived-type
outputs.** Added 2026-12-02 (cam5 CPU/GPU work, CHANGELOG.md L17725).
`capture_driver_ir.py` (`compare_components`, PR #210) wraps every derived-type
output compare in `#ifndef USE_GPU` and prints `SKIP: <name> (derived type)
not compared in a GPU build`, because PUMAS kept `proc_rates` on the device
and its host copy was not the result. Since PUMAS a2f4ada copies the
components back after `micro_pumas_tend`, the host copy is the result, but
the GPU replay of `micro_pumas_ccpp` still skips all 119 `micro_proc_rates_out%*`
fields; only the CPU replay checks them, so a GPU-only difference in them
(e.g. what the copyout fix cured) is invisible to replays. Change: compare
derived-type outputs in GPU builds too (or skip only components a `.meta`
marks device-resident); golden update; regenerate and rerun the cam5 and
pumas GPU replays.

**ID: `acc-host-written-device-arg`. Warn when a scheme argument the scheme
writes in a kernel is also used in its host code while device-resident.**
Added 2026-11-08 (found analysing the xdsl72gpu pumas diffs). An "either"
argument the entry point (or, through `apply_callee_residency`, its callee)
also references in host code is ACC_HOST: left on the host for that call,
and the cap syncs around it (`update self` before, `update device` after if
it may write). That is correct only when the kernels do not write it: if a
kernel writes it through a present-or-copy clause and the variable is
device-resident, the clause finds it present and copies nothing back, the
host code sees a stale copy, and the cap's push overwrites the kernel's
result. Not hit yet (the four pumas host arguments are intent(in)). Wanted:
a generation warning (classifier: the argument appears in a `copy`/
`copyout` clause or is assigned in a compute body, and is ACC_HOST, and is
device data elsewhere in the suite), naming the fix in the scheme: an
`update self(x) if_present` / `update device(x) if_present` around its
host use.

**ID: `wv-saturation-ccppize`. Resolved (2026-11-11).** CHANGELOG.md L14786.

**ID: `wv-sat-methods-move`. Move `wv_sat_methods.F90` out of
`to_be_ccppized/`.** Added 2026-11-11 (from `wv-saturation-ccppize`).
It already uses no host modules, but stayed in `to_be_ccppized/` because
PUMAS's `micro_pumas_ccpp.meta` (ESCOMP/PUMAS submodule) lists it as
`dependencies = ../../../to_be_ccppized/wv_sat_methods.F90`, a path
into atmospheric_physics' layout from inside another repository.
Moving it to `schemes/utilities/` beside `wv_saturation.F90` needs a
one-line PUMAS PR and the PUMAS submodule bump in the same
atmospheric_physics PR (else cam5, cam7 and pumas fail at generation).
Do it with the next PUMAS change; build-only, no answer change.
Details added 2026-11-13: not blocking (the user's call) -- the capture
replays find modules by name anywhere in the atmospheric_physics checkout
(`module_definitions`), so the location does not matter to them. Keep it
a pure library (no `.meta`, no phases; module name and public interface
unchanged): `wv_saturation_init` is its only initializer and PUMAS
(`micro_pumas_v1`, `micro_mg1_0`) `use`s it directly. The same commit
changes `schemes/utilities/wv_saturation.meta`
`dependencies = ../../to_be_ccppized/wv_sat_methods.F90` to
`wv_sat_methods.F90`, and may switch its private `r8` to `kind_phys`
(same kind, bit-for-bit; keep the `wv_sat_methods_init` `kind`
argument). No CAM-SIMA change; ESCOMP CAM's `bld/configure` already has
`src/atmos_phys/schemes/utilities` on its Filepath. Test: cap generation
of pumas and cam4, and a CPU snapshot test. Upstream: propose
`schemes/utilities/` (reviewers may prefer `phys_utils/`, which needs
human confirmation per AGENTS.md).

**ID: `scheme-io-capture-mpi-reach-renames`. The MPI check does not follow
renamed procedures.** Added 2026-11-06. `mpi_reach` follows calls by
procedure name only; a procedure USEd under another name (`use m, only:
local => remote`) is not followed, so an MPI call behind one is missed
and its phase captured. `module_state_access` resolves the renames
since `scheme-io-capture-ddt-args` (the `qsat_ice` case); do the same in
`mpi_reach` and check which captured phases it newly leaves out.

**ID: `scheme-io-capture-generation-speed`. Merged (2026-11-24)** into `capture-generation-speed` (same code: per-call `source_closure` indexes, uncached `module_definitions`, no `--jobs` pool).

**ID: `scheme-io-capture-driver-as-ir`. Resolved (2026-11-06, PR #199).** CHANGELOG.md L14223.

**ID: `scheme-io-capture-real-kinds`. Resolved (2026-11-05, PR #198).** CHANGELOG.md L14186.

**ID: `scheme-io-capture-uncaptured-phases`. Resolved (2026-11-05, PR #196).** CHANGELOG.md L14129.

**ID: `scheme-io-capture-skip-message`. Resolved (2026-11-05, PR #197).** CHANGELOG.md L14160.

**ID: `scheme-io-capture-kinds-deps`. Resolved (2026-11-05, PR #193).** CHANGELOG.md L14012.

**ID: `scheme-io-capture-log-unit`. Resolved (2026-11-05, PR #192).** CHANGELOG.md L13987.

**ID: `scheme-io-capture-exact-compare`. Resolved (2026-11-05, PR #191).** CHANGELOG.md L13959.

**ID: `scheme-io-capture-constituent-index-table`. Resolved (2026-11-05, PR #194).** CHANGELOG.md L14043.

**ID: `scheme-io-capture-rrtmgp-coverage`. Resolved (confirmed 2026-11-24)** -- F2000_C4 capture c18a has radiation and non-radiation steps (`calc_sw/lw_heat` 1 on calls 5, 7, 9, 11); replays pass CPU and GPU, CHANGELOG.md L16898-16901 (except the three drivers disabled under `rrtmgp-intent-out-unassigned`).

**ID: `scheme-io-capture-rank-select`. Resolved (2026-11-16)** -- capture entries take `ranks=` (CAM-SIMA `XDSL_CCPP_CAPTURE_RANKS`, `/cam-sima-capture` rank report); c10a daylit rrtmgp replays pass 56/56 on CPU and GPU. CHANGELOG.md L15629, L15692, L15721.

**ID: `scheme-io-capture-optional-args`. v2 follow-on: `optional`-argument
support.** Deliberately out of v1 scope from the original design proposal
onward — confirmed zero occurrences of `optional` across the entire real
target corpus (183 `.meta` files under `src/physics/ncar_ccpp/schemes/`
in CAM-SIMA, zero in this repo's own `examples/`), so the real
implementation cost (synthesizing new control flow around a possibly-
absent array-section argument, in both the capture pass's IR insertion
and the generated test driver's own call/declaration logic) wasn't a
good trade against shipping v1 for schemes that actually exist. Revisit
if `--capture-scheme` is ever pointed at a scheme that genuinely uses
`optional`.

**ID: `scheme-io-capture-task-volume`. Resolved (2026-10-18, PR #144)** —
the `flag_for_mpi_root` guard closes both halves of this item's original
scope (the write race AND unbounded multi-task volume, by restricting
capture to one task) with a simpler mechanism than the task-id-in-
filename approach originally envisioned. CHANGELOG.md L12426.

**ID: `scheme-io-capture-ddt-args`. Resolved (2026-11-06, PR #203).** CHANGELOG.md L14461.

**ID: `capture-size-bounds`. Resolved (2026-11-06, PR #204).** CHANGELOG.md L14523.

**ID: `capture-compile-flags`. Resolved (2026-11-06, PR #204).** CHANGELOG.md L14523.

**ID: `scheme-io-capture-size-bounds-recapture`. Resolved (confirmed 2026-11-24)** -- gw_cam4 recaptured as c15a-c (CHANGELOG.md L16327), cam4 list as F2000_C4 c18a. Left over: the old QPC4 `capture_cam4` c03f predates PR #204 and three of its GPU replays (`hb_*`) fail; recapture or retire it.

**ID: `scheme-io-capture-rte-objects`. Resolved (2026-11-16)** -- every RRTMGP scheme with RTE objects replays (handlers, kdist from the gas optics init, device-resident objects in GPU drivers, daylit ranks, McICA); c10a 61/61 CPU+GPU. CHANGELOG.md L15271-L15504, L15767.

**ID: `capture-interpolate-data`. Resolved (2026-11-15)** -- `phys_utils/atmos_phys_interp_utils.F90` in atmospheric_physics replaces CAM-SIMA's `interpolate_data`; rrtmgp, mcsp and gw_cam7 replays pass on CPU and GPU. CHANGELOG.md L15560.

**ID: `capture-cam-time-coord`. CAM-SIMA's `cam_time_coord` blocks the
`solar_irradiance_data` replay.** Added 2026-11-15. The scheme is left out
of the rrtmgp and cam4 capture lists ("file I/O"); a generation with it
listed (c08g inputs) reports the driver as not built: `cam_time_coord`
(`src/utils/cam_time_coord.F90`) is a CAM-SIMA host module, which itself
uses PIO, `time_manager` (`get_curr_date`, calendar), `cam_abortutils`,
`cam_logfile` and `spmd_utils`. Even with the module, the replay has no
model clock: `solar_irradiance_data_timestep_init` advances `time_coord`
from the current date and, on a new time slice, reads `ssi`/`tsi` from the
irradiance file, so the slice and interpolation weights come from the
date. Fix, as for `capture-interpolate-data`: move the time-coordinate
logic the scheme uses into atmospheric_physics, reading through
`ccpp_io_reader` (the plain-NetCDF submodule serves the replay) and taking
the current date as a scheme argument, so the capture records it. Low
priority for the GPU work: the scheme stays on the host (1-D spectral data,
no column loop; `gpu-port-scheme-checklist` table).

**ID: `capture-tracer-data`. CAM-SIMA host modules block the
`prescribed_*`/`prescribe_*` data-reader replays.** Added 2026-11-15.
Generation-only checks (the trcdata_bam captures; c08g and an F2000_C4
case for the `prescribe_*` schemes) report these drivers as not built:
- `prescribed_ozone`: `tracer_data`, `cam_history`, `string_utils` (via
  `ccpp_chem_utils`);
- `prescribed_aerosols`: `tracer_data`, `cam_history`, `time_manager`,
  `string_utils`;
- `prescribed_volcanic_aerosol`: `tracer_data`, `cam_history`,
  `cam_history_support`, `string_utils`;
- `prescribed_aerosol_deposition_flux`: `tracer_data`, `cam_history`,
  `cam_history_support`;
- `prescribe_lower_boundary_conditions`: `tracer_data`, `time_manager`,
  `gmean_mod`;
- `prescribe_radiative_gas_concentrations`: the same three, through
  `prescribe_lower_boundary_conditions`, whose module state it reads
  (set by its init and every `timestep_init`).
`tracer_data` (`src/utils/tracer_data.F90`) is the main blocker: a
time-interpolated file reader, so even with the module a replay has no
model clock to choose the time slices and weights (as in
`capture-cam-time-coord`). `cam_history` is history output only;
`gmean_mod` is a global MPI reduction a one-process replay cannot
reproduce; `string_utils` has an atmospheric_physics counterpart,
`atmos_phys_string_utils`. Fix, as for `capture-interpolate-data`: move
the `tracer_data` routines the schemes use into atmospheric_physics,
reading through `ccpp_io_reader` and taking the date as an argument;
move history output out of the readers (diagnostics schemes) or leave it
out of the replays; decide `gmean`. Low priority for the GPU work: the
port plan keeps these readers on the host. Not in this item:
`prescribe_radiative_gas_vertical_profiles` uses physics modules only and
builds; it was missing only from the cam4 capture lists (added
2026-11-15 to `capture_cam4`/`capture_F2000_C4` `unit-tests.txt`).

**ID: `capture-generation-speed`. Capture generation is slow.** Added
2026-11-15. A generation with capture on (c09a rrtmgp inputs, 28-scheme
list) takes about 30 s, the same on HEAD 4c995a8, against about 6.6 s
for a cam4 generation without capture (`generator-speed`). The time goes
to the capture planning (`_drop_mpi_capture_phases`,
`_plan_state_setup`, `_plan_ddt_layouts`, `_plan_produced_args`,
`_write_capture_cmake`): `source_closure` builds
`module_definitions(root)` -- an fparser scan of every `.F90` under the
scheme's repository and each `--capture-source-root` -- afresh for every
scheme's closure (only the per-file scan is cached), all in the main
process. Options: one module index per root per generation, scanning in
the `--jobs` worker pool, or both. Profile first. Not urgent: capture
generation runs only in capture cases.

Update 2026-11-24 (backlog review): absorbs
`scheme-io-capture-generation-speed` (same code: per-call `source_closure`
indexes, uncached `module_definitions` in `module_dependency_resolver.py`,
capture planning outside the `--jobs` pool).

**ID: `capture-setup-produced-args`. Resolved (2026-11-15)** -- setup phases get their own setups and produced arguments (`kdist` for `rrtmgp_inputs_setup_init`). CHANGELOG.md L15560.

**ID: `capture-cam-thermo-formula`. Resolved (2026-11-19)** -- CHANGELOG.md L16400 (with `gpu-port-check-energy-chng`).

**ID: `capture-shr-randnum`. Resolved (2026-11-16)** -- C sources resolved from bind(c) interfaces and built with C enabled; RandNum roots from cam_autogen; c10a McICA replays pass CPU+GPU. CHANGELOG.md L15767.

**ID: `unit-test-scheme-changes`. Revisit the scheme edits made only so
the per-scheme unit tests (capture replays) can pass.** Added 2026-11-14
at the user's request: once every scheme has a replay, review each edit
listed here (keep, rework, or send upstream) and check its cost. Every
such edit is also noted in its commit message. List (repository, file,
change, why):
- atmospheric_physics `schemes/rrtmgp/rrtmgp_inputs.F90`: zero `tau`
  (and `ssa`, `g` for SW) of `atm_optics_lw/sw`, `aer_lw/sw`, and the
  four `sources_lw` arrays after each allocation. They were left
  undefined until gas optics / aerosols set them, so the
  `test_rrtmgp_inputs` replay compared undefined memory. Answer-neutral;
  one extra pass over each array per radiation call (gas optics zeroes
  `tau` again). Since 2026-11-17 the fills run on the device (RTE's
  `zero_array` after `enter data create`; `rrtmgp-rte-object-residency`).
- atmospheric_physics `schemes/rrtmgp/rrtmgp_lw_rte.F90`: `lw_Ds = 0`
  (on the device, `!$acc kernels`) when `use_LW_optimal_angles` is off;
  intent(out) but set only on the optimal-angles path, so
  `test_rrtmgp_lw_rte` compared undefined memory. Answer-neutral (unused
  on that path); one small kernel per LW call.
- atmospheric_physics `schemes/rrtmgp/rrtmgp_lw_cloud_optics.F90`
  (2026-11-15): zero `snow_lw_abs` when `do_snow` is off and
  `grau_lw_abs` when `do_graupel` is off (as the SW scheme already does
  for `snow_tau`/`grau_tau`), and `cloud_lw%optical_props%tau` after
  `alloc_1scl` (filled later by `rrtmgp_lw_mcica_subcol_gen`). All were
  intent(out) but left undefined, so `test_rrtmgp_lw_cloud_optics`
  compared undefined memory. Answer-neutral; one extra pass over each
  array per LW call. Since 2026-11-17 the `tau` fill runs on the device
  (`zero_array`; `rrtmgp-rte-object-residency`).
- atmospheric_physics `schemes/gravity_wave_drag/gravity_wave_drag_frontogenesis.F90`
  (2026-11-15): zero `ubm`/`ubi` at the top of `gw_front_src`, which sets
  them only down to the source level. Below it the host arrays kept
  another gravity-wave scheme's values, so
  `test_gravity_wave_drag_frontogenesis` compared them. Physics
  answer-neutral (those levels are not read); host values below the
  source level are now 0. One extra pass over two (ncol, pver) arrays
  per call.
- atmospheric_physics `schemes/gravity_wave_drag/gravity_wave_drag_convection.F90`
  (2026-11-15): zero `ubi` in `gw_beres_src` before it is set; the bottom
  interface was never written, so the host array kept another
  gravity-wave scheme's values there and
  `test_gravity_wave_drag_convection_deep` compared them. Physics
  answer-neutral (not read); the host's bottom-interface value is now 0.
  One extra pass over one (ncol, pverp) array per call.
- atmospheric_physics `schemes/rrtmgp/rrtmgp_inputs.F90`,
  `rrtmgp_lw_cloud_optics.F90`, `rrtmgp_sw_cloud_optics.F90` (+ `.meta`,
  2026-12-03, "group A"): 19 outputs the run phase leaves unchanged on
  timesteps without radiation (`emis_sfc`, `cldfprime`, `t_sfc`; the four
  LW `*_lw_abs`; the six SW `*_tau*` and six `*_icld_vistau`/
  `tot_cld_vistau`) go from intent(out) to inout, with new init phases
  that zero them. As intent(out) they were undefined on those steps, so
  the replays compared undefined memory. Answer-neutral (they keep the
  last radiation step's values, as before in practice); one zero fill at
  init. Not done for the per-call `nday`-sized arrays (`t_day`,
  `pmid_day`, `pint_day`, `coszrs_day`, `alb_dir`, `alb_dif`, `sfac`,
  `toa_src_sw`; cap-local, reallocated each call) or for `t_rad`,
  `pmid_rad`, `pint_rad`, `lw_Ds` (user's choice): their replays still
  fail on non-radiation steps (c26n, CPU and GPU alike).
- atmospheric_physics `schemes/mmm/mmm_physics_compat.F90` (+ `.meta`,
  2026-12-03, "MMM option A"): `mmm_physics_accumulate_tendencies`
  updates `nwfa`, `nifa`, `nbca` and `volg` through `constituents` by
  index (looked up in a new init phase, as for O3) instead of as separate
  arguments. The host passed them as slices of `constituents`, so the
  separate arguments aliased `constituents` while both were updated, and
  the replay (which passes separate arrays) disagreed with the capture.
  Answer-neutral; four index lookups at init.

**ID: `scheme-io-capture-group-replay`. Replay a whole generated group
subroutine.** Added 2026-10-28. Per-scheme replay checks one scheme's
numerics but not the data movement the generated suite cap does between
schemes on the GPU (`copy`/`present` regions, `update self/device`
around CPU schemes), which is where `gpu-sync-intent-aware` and
`constituent-device-residency` can go wrong. Instead, capture one
group's subroutine (e.g. `kessler_test_physics_before_coupler`) on the
CPU: every argument at entry, the suite cap's module variables the group
reads (`exner`, `theta`, `qv_dry`, `temp_prev`, ...), and every
`intent(out/inout)` value at exit. Generate a driver that restores them,
emits the residency the host cap would establish around the call
(`enter data`/`exit data` for the variables `GPUCcppCapPass` makes
resident; the generator knows them), calls the real generated group
subroutine linked with the real scheme objects, and compares against the
capture with the existing tolerance config. Built with `-acc` on a GPU
node, it runs in minutes; it generalizes `examples/kessler`'s
hand-written `run_cpu_gpu_parity.sh`/`check_cpu_gpu_parity.py` (six
global sums, bit-for-bit only, one suite) to any suite and whole fields.
Open: replay at the group level (driver emulates the host cap's
residency and constituent views) vs at `ccpp_physics_run` (covers the
host cap's own directives, but its inputs are host-model module
variables); suite state that crosses phases (capture it at group entry,
or replay timestep_init -> run -> timestep_final). Needs
`scheme-io-capture-rte-objects` for groups with RTE-RRTMGP
derived-type arguments. A flattened composite
has no subroutine of its own; package caps (2f) would allow
package-scoped replay later.
Not in the Kessler GPU plan (2026-11-02, see `gpu-fphystest-kessler`):
the CAM-SIMA regression plus dropsonde covers cross-scheme data movement
without a driver that needs MPI and `cam_history` stand-ins. A
package-cap replay (a package's segments in order, its private state
carried between them, no host modules) is the possible middle ground if
package caps become the default.

Update 2026-11-24 (backlog review): its prerequisite
`scheme-io-capture-rte-objects` is resolved.

**ID: `dropsonde-cuda-gdb-device-read`. Let dropsonde read GPU copies
through cuda-gdb.** Added 2026-11-02. dropsonde
(hplin-ucar/dropsonde, `dropsonde_gdb.py`) compares a CPU and a GPU
CAM-SIMA run scheme call by scheme call, under gdb, reading host memory
only: for device data it re-reads after the cap's own `!$acc update
self`. As the Kessler port removes those syncs (`gpu-fphystest-kessler`
steps 4 and 6), more arguments stay on the GPU and dropsonde reads stale
host copies. Do it once enough schemes are ported that this matters.
The approach tried in 2026-09 (gdb calling `acc_update_self` /
`acc_deviceptr` in the live model, under gdb and cuda-gdb) corrupted GPU
memory or hung and must not be retried. This one only reads:
- cuda-gdb reads GPU global memory passively at a host breakpoint
  (`print *(@global double *)ADDR@N`).
- The device address comes from a table the generated cap fills under a
  debug flag (xdsl-ccpp): per device-resident argument, host and device
  addresses from `acc_deviceptr` or `host_data use_device` -- compiled
  code calling the runtime is safe, gdb calling it is not. The
  alternative, decoding nvhpc's OpenACC present table, is undocumented
  and thread-local: not worth it.
- Kernels must have finished at the breakpoint: `NV_ACC_SYNCHRONOUS=1`
  or `CUDA_LAUNCH_BLOCKING=1` in the environment, no injected calls.
Plan: (1) feasibility, 1-2 days -- a small OpenACC Fortran program whose
kernel writes an array only on the device, read under a Python-enabled
cuda-gdb on Derecho through `@global`, first with the printed device
pointer, then through the address table; (2) the table in xdsl-ccpp
(flag, `--directive acc` only); (3) the read in dropsonde
(`nvhpc-gpu-support` lineage) and in `compare_captures.py`. Risks: the
unexplained SIGKILL of nvhpc DEBUG runs under gdb after each timestep
may recur; cuda-gdb's Python support on Derecho.


## Someday-maybe: composite schemes (packages with slots and hooks)

ID: `composite-scheme`. **Stage 1 and the Stage 2 core resolved
(2026-10-19/20); follow-ons below are open.** Full design, worked RRTMGP
example and staged plans: `composite_scheme_plan.md`. CHANGELOG.md L12572.

Let a physics parameterization be written as an exchangeable **package**
(composite scheme): a Python function whose body composes schemes, with
**slots** (swappable science components with package defaults, e.g. cloud
optics, McICA/overlap) and **hooks** (host code the host must supply, e.g.
diagnostics, gas source). The package is called from a host-owned adapter
and from group functions (`def physics_after_coupler()`). Motivated by the
RRTMGP block of `suite_cam4.xml`: 40 entries, only 11 doing radiative
transfer.

- **Stage 1. Resolved (2026-10-19, PRs #148/#149 + RRTMGP example)** —
  Python composition, path-free `ccpp_scheme_ref`, CMake `PY_SUITE`, and
  helloworld/advection/RRTMGP composite examples. CHANGELOG.md L12600.
- **Stage 2 core (S2-0..S2-3). Resolved (2026-10-19/20, CAM-SIMA PR #3,
  PRs #151/#152/#153)** — CHANGELOG.md L12657.
- **Open follow-ons** (none scheduled; see plan §11):
  - `composite-when-gating` — **S2-4, run-time conditional** (`with when(...)`) — deferred: gating
    RRTMGP's entry points would change diagnostics history on non-radiation
    steps (see CAM-SIMA #482). Plan §11.3, "S2-4 decision".
  - **GPU residency validation of the composite path. Resolved for the
    flatten lowering (2026-10-20)** — unit test
    `test_private_device_array_keeps_gpu_residency` (`tests/unit/test_package_scope.py`):
    a package-private `memory_space = device` array gets the same OpenACC
    code (`declare create`, `enter data create`, `exit data delete`) as
    without the package. The RRTMGP GPU pair (`/cam-sima-rrtmgp <id> gpu`)
    only checks build and run, since RRTMGP declares no device-resident
    arguments. A compiled end-to-end check would need a composite version of a
    CAM-SIMA GPU suite with device-resident arguments (e.g. kessler).
  - `composite-package-caps` — **2f/2g, per-package cap with GPU residency** — designed 2026-10-20,
    `composite_scheme_plan.md` §12 (segmentation at hooks in every phase,
    package-private state in the package cap, package caps never move data,
    kessler FPHYStest on GPU as the gate). Staged: 2f-1 segmentation
    analysis (`transforms/package_segments.py`, in `--list-package-scope`);
    2f-2 package caps on CPU; 2g on GPU; then a default-switch decision.
    2f-1 and 2f-2 done (`--package-caps`; RRTMGP pair s25f accepted
    2026-10-21); 2g done (Kessler gate, CPU s27b and GPU s29a passed
    2026-10-23). Remaining: the default switch -- deferred by the user
    (2026-10-23): XML stays the default until package caps are tested
    further -- and the open gaps below.
  - **ID: `chunked-column-slicing` (was `package-cap-private-slicing`). Resolved (2026-10-23)** — suite-owned arrays are now allocated over all columns and sliced to the current ones, in suite caps and package caps. CHANGELOG.md L12709.
  - `package-cap-loop-gpu-sync` — **no host/device syncs for calls inside a
    package-only loop; OpenACC only** — 2g-2's syncs
    (`_inject_suite_owned_gpu_update`, `_inject_segment_interface_gpu_update`)
    see only the error-guarded calls at a segment's top level, so a host
    scheme inside a loop held by a segment gets no `update self/device` (the
    suite cap has the same gap for its own variables). The syncs are emitted
    as OpenACC only; the OpenMP target backend has no package-cap
    equivalent. Plan §12, 2g-2.
    Update 2026-11-24 (backlog review): the loop half is done:
    `cap_shared.iter_call_guards` walks SubcycleLoopOp bodies and
    `suitecap/gpu.py` `_scheme_calls` uses it for suite-owned and
    segment-interface syncs (CHANGELOG.md L14633). Left: the OpenMP equivalent
    (`gpu.py` hard-codes `emit_coalesced_updates("acc", ...)`).
  - `package-cap-runtime-loop-count` — **package-only loops with a run-time
    count are rejected** — `lower_packages._check_loops` refuses a loop that
    holds only package code unless its count is a literal, since the segment
    would need the count as an argument. RRTMGP's diagnostic loop holds a
    hook, so it stays in the suite cap and is unaffected. Plan §12, 2f-2.
  - `package-cap-tooling` — **consumers that don't look inside package
    caps** — constituents declared or used inside a package (correctness, if
    a package ever needs them), the `resolved_vars.json` details of segment
    arguments, scheme I/O capture and variable tracking (completeness). These
    passes see the synthetic segment schemes, not the schemes inside the
    `ccpp.package_cap` op. Plan §12, 2f-2.
  - `package-cap-segment-names` — **routine names repeat the phase** —
    non-run segments are named `<entry>_<phase>_<n>` (so they don't share a
    scheme name with run segment `<entry>_<n>`), and CCPP appends the phase
    again: `kessler_microphysics_init_1_init`, `rrtmgp_prepare_init_1_init`.
    Dropping the phase from the segment name would make run and init
    segments one scheme, called in both phases at both places; shortening
    needs a different segment-naming scheme. Cosmetic. Plan §12, 2g.
  - Behaviour-neutral differences from the flattened cap, found by the
    Kessler gate: `canonical-error-arg-order`, `package-scheme-list-order`
    (see "Other flagged issues").
  - `composite-multi-package-scoping` — **Scoping between packages** — needs a multi-package suite (e.g. a
    CAM4/QPC4 composite); the RRTMGP test has one package.
  - `composite-forloop-index` — **Loop index from `forLoop`** — would remove the `next_call` hook and the
    `rrtmgp_subcycle` counter.

  Cross-group agreement on the public radiation interface is governance,
  not a sizable task.

Upstream atmospheric_physics prerequisites (not xdsl tooling, recorded in
the plan doc):
- `rrtmgp-split-mixed-schemes` — split the four mixed host/package schemes
  (`rrtmgp_pre`, `rrtmgp_post`, `rrtmgp_inputs`, `*_calculate_fluxes`); the
  `rrtmgp_pre`/`rrtmgp_post` split is worked out in plan §11.6 (shared state
  13 → 2);
- `rrtmgp-heating-rate-names` — decide separate standard names for RRTMGP's
  heating rates and CAM's carried-over heating (the remaining 2 shared-state
  names);
- `rrtmgp-iter-num-column-bug` — fix the latent `iter_num` column-block bug
  in `rrtmgp_sw_gas_optics`/`rrtmgp_sw_rte`/`rrtmgp_lw_gas_optics`.

SW/LW diagnostic-loop fusion was deliberately rejected (different
radiation frequencies).

## Someday-maybe: process splitting

ID: `process-split`. Added 2026-10-20. Neither capgen-v1 nor xdsl-ccpp can
run schemes process-split, where every process starts from the same state
and the increments are summed. Both support only time splitting (sequential
in-place updates). capgen-v1 never implemented it: the old capgen
`ProcessSplit` class was a stub that raised "not yet implemented". The
obstacle in capgen is that schemes update host arrays in place through
`intent(inout)`, the framework keeps no copies of state, and metadata
doesn't link a tendency to its state variable.

Approach for xdsl-ccpp: compute increments **by difference**, so neither the
schemes nor the metadata need to change. For each region: snapshot every
variable any scheme in it writes (`x0 = x`), run each process on its own
private copy (`x_i = x0`), then combine (`x = x0 + Σ(x_i − x0)`). A process
may be several schemes run in sequence. Existing machinery to build on: the
per-call-site temporary + write-back pattern of unit/kind conversion
(`KindCastOp`/`UnitConvertOp`/`*WriteBackOp` in `suite_cap`), the
`SubcycleOp` region lowering, per-call intents in `SuiteVarOccurrence`, and
the residency passes. The Python frontend would express it like
`forLoop`, and suits it better than XML because combine rules can be Python
objects:

```python
with process_split(combine={"air_temperature": SUM_INCREMENTS,
                            "precipitation_rate": EXCLUSIVE}):
    with process():
        deep_convection(); shallow_convection()
    with process():
        vertical_diffusion()
```

The analysis itself belongs in a pass, so an XML `<process_split>` element
could reach the same machinery.

- `call-site-arg-rebind` — **Rebind a scheme argument to a different
  variable at the call site** (S-M). Today a call-site keyword override
  accepts only a compile-time literal (`SchemeDescriptor.__call__` →
  `arg_overrides` → `name=literal`). Allowing e.g.
  `vdiff(air_temperature=copy_of("air_temperature"))` would let a suite
  author build process splitting by hand with small copy/sum schemes, like
  UFS's `phys_ps` group. It is useful independently and is a stepping stone
  to `process-split-region`.
- `process-split-region` — **`ProcessSplitOp` with increments by
  difference, CPU only** (L). Covers a new dialect op, Python frontend
  context managers (plus optionally an XML element), a pass that computes
  each region's write set, `suite_cap` lowering (snapshot, private copy,
  accumulate ops), `print_ftn` emission, and the datatable and
  variable-tracking tools. Touches roughly the same 8 files as `SubcycleOp`.
- `process-split-gpu` — **Device-resident snapshot and private copies**
  (M-L). Extends `gpu_data_pass`/`gpu_ccpp_cap_pass` to cover the new
  temporaries and keeps copy/accumulate on the device. Device memory grows
  with the number of processes per region.
- `process-split-combine-policy` — **Combine and fixer rules** (not sized;
  science decision). Summing increments works for temperature, winds and
  constituents, but not for integers, logicals, flags or characters, or for
  an `intent(out)` diagnostic written by two processes (error, sum, or
  last writer?). Summed increments can also push a constituent negative even
  when each process kept it positive, so positivity and energy fixers must
  run either per process or after combining. Also needs a rule for `errflg`
  across processes. Default should be an error for any variable without an
  explicit rule. Settle this with CAM/UFS physics developers before fixing
  the IR design of `process-split-region`.
- **ID: `process-split-terminology`. Resolved (2026-10-20)** — the four
  agent-written "process-split state update" comments on `apply_heating_rate()`
  in `composite_scheme_plan.md` and `cam_rrtmgp_adapter.py` now say time-split.

## Someday-maybe: suite data footprint

ID: `suite-data-footprint-report`. Added 2026-11-24 (user, from a discussion
on reducing the data a simulation uses). A read-only report, not a transform:
which suite variables exist, how big they are, and how long each one is live.
Motivation (user, 2026-11-25): **GPU memory**. Today cam4 runs with a CPU
dycore; later the dycore is GPU-resident and the physics larger (CAM5, CAM7),
so every saving in device memory counts. The report counts device-resident
bytes separately (memory_space / GPU residency per variable) and groups the
live ranges by package and by group, to size a shared scratch pool (storage
reused across packages, sized to the largest package's package-local scratch).
Example: `python -m xdsl_ccpp.tools.data_report CASE_DIR --ncol N`.

- Inputs exist: `tools/cam_case.py` finds a built case's suite, scheme and host
  metadata (as cap_oracle does); `tools/ccpp_track_variables.py` follows one
  standard name through a suite; `gpu_data_pass.py` already walks the suite in
  execution order (groups, subcycles, before/after-coupler parts).
- Walk the run phases in order and record every argument use (call index,
  scheme, standard name, intent). Per standard name report: owner (host, suite
  interstitial, constituent), bytes from the dimensions (`--ncol`, `pver` from
  the case), live range (first write to last read), and a class:
  - *persistent*: read in a step before any write in that step;
  - *scratch*: written, then read later in the same step;
  - *dead*: suite-owned, written and never read;
  - *host, outside view*: host variables only written by the suite (the
    dycore, coupler or history may read them).
- Output: table sorted by bytes plus totals per class. Large scratch variables
  with short live ranges are the candidates for shared storage.
- Care points: subcycle loops (a write in iteration 1 read in iteration 2),
  conditionally active arguments, `inout` counted as read and write.
- Blind spots: trusts declared intents; no module-level state inside schemes;
  opaque derived types and the whole constituent array; history output is
  chosen at run time, so "dead" is solid only for suite-owned interstitials.
- Optional extension (+1-2 days): fparser2 check per entry point -- `in`
  arguments never referenced, `inout` arguments written before read.
- Tests: a small test suite with hand-computed classes; spot-check a handful of
  cam4 variables against `suite_cam4.xml`.
- Not in scope: the transform (interstitials sharing storage by live range,
  1-2+ weeks: allocation pool or pointer aliasing in the cap, consistent GPU
  data regions and `present` clauses, capture/replay tooling). Decide on it
  only after the report shows the saving.

## GPU residency verification

Found 2026-10-19 while building `examples/advection_composite`:
`examples/advection/cld_ice.meta` (and `examples/advection_flat_host`'s
identical copy) declared `cld_ice_array` host-resident in `cld_ice_run`
although the routine's own kernel asserts
`!$acc parallel loop ... present(qv,cld_ice_array,temp)`. The generated
suite cap therefore wrapped `cld_ice_run` in
`!$acc update self/device(cld_ice_cld_ice_array)`, whose trailing
`update device` can overwrite the kernel's device-side result. Fixed in the
`composite-scheme` PR 2 (one `memory_space = device` line per file, plus
regenerated `advection-xml` FileCheck goldens); unit test
`test_py_composite_suite_generates_same_caps_as_xml` now cross-checks
advection's hand-written `.meta` against `.meta` generated from the
`!$ccpp`/`!$acc`-annotated sources. The bug survived since July because
nothing in CI ever executes generated OpenACC: the gnu/intel jobs ignore
`!$acc`, and the manual-only nvhpc job runs on a GPU-less runner with
`ARCH=CPU` (`-noacc`). Two follow-ons:

- **ID: `acc-meta-residency-check`. Resolved (2026-11-02, PR #187)** -- CHANGELOG.md L13862.
- `gpu-ci` — **CI that actually runs generated OpenACC on a GPU.** GitHub's
  standard hosted runners have no GPU, so this needs a GPU-equipped runner:
  a paid GitHub GPU runner, or a self-hosted/scheduled job on NCAR
  hardware (e.g. a Derecho GPU node, with the PBS submission and
  credential handling that implies). Also requires the GPU-capable
  examples (`advection`, `advection_flat_host`, `advection_nometa`,
  `advection_composite`, `kessler`) to build with `ARCH=GPU`, and their
  host-integration checks to be sensitive enough to detect wrong data
  movement (not yet confirmed for `advection`'s `compare_data`). The
  runner/hosting choice is an infrastructure and funding decision outside
  this project's unilateral control.
- `gpu-conversion-residency` — **Device-resident args that need a unit or
  kind conversion get a host-only temporary.** The suite cap builds
  `<arg>_unit_conv`/`<arg>_kind_cast` (`suite_cap.py`, ~L1060-1120) as a
  whole-array host assignment, with no `!$acc`/`!$omp` directive, so a kernel
  asserting `present(<arg>)` would fail. Latent (checked 2026-10-20): none of
  the 6 CAM-SIMA GPU tests has a conversion; the only conversion in any
  CAM-SIMA suite is `dpdry` Pa→hPa for `zm_conv_convtran` (CPU-only today).
  Fix: create the temporary on the device and run the conversion (and the
  `inout`/`out` write-back) there -- `acc kernels` around the array
  assignment, or an explicit loop nest for `--directive omp` -- ideally with
  xDSL's `acc`/`omp` dialects (needs `xdsl-upgrade`). Must land before ZM
  convection, or any scheme whose units/kinds differ from the host's, runs
  on the GPU with device-resident args. Package caps (2f) inherit it.
  Update 2026-11-24 (backlog review): `zm_conv_convtran` is GPU-ported, so this
  is no longer CPU-only: the `dpdry_unit_conv` host temporary (built with no
  directive) works only because the scheme's clause is present-or-copy
  (`copyin`) and `dpdry` is read-only on the device. Latent risk if the clause
  becomes `present`.
  Update 2026-11-28: per-call unit conversions done (CHANGELOG
  "gpu-conversion-residency: per-call unit conversions on the device"):
  `GPUDataPass` creates the temporary on the device and converts (and writes
  back) in an `acc kernels` / `omp target` region at the call, with local ops,
  not xDSL's `acc` dialect (`xdsl-upgrade` not needed). cam4's `dpdry` no
  longer goes through the host. Remaining, none used by a CAM-SIMA suite:
  (1) a conversion every scheme shares is done once at the suite-function
  boundary on the host, and the GPU syncs then target the suite dummy, not
  the temporary the schemes see -- with mixed host/device schemes a host
  scheme reads a stale temporary; fix by marshaling per call when a device
  scheme uses the standard name, or by moving the syncs to the temporary
  (per-call changes CPU answers for inout args: a round trip per call);
  (2) kind casts (`KindCastOp`) and vertical flips (`VerticalFlipOp`) of
  device args still run on the host.
- `xdsl-upgrade` — **Move the xDSL pin from 0.56.1 to 0.74.0**
  (`pyproject.toml`). 0.64.0+ ships a full port of MLIR's OpenACC dialect
  (`acc.parallel`/`kernels`/`loop`, `acc.data`/`enter_data`/`exit_data`/
  `update`, clause ops); `omp` is already present. ~18 releases: expect API
  changes in IRDL, the rewriter and parser/printer. Own PR, no behaviour
  change, full test suites + a CAM-SIMA regression run. Enables
  `gpu-conversion-residency` with upstream dialects and, later, replacing
  xdsl_ccpp's hand-written `Acc*`/`Omp*` data-directive ops.
  Update 2026-11-24 (backlog review): still pinned at 0.56.1; recheck the
  0.74.0 target and release count before starting.
- `constituent-device-residency` — resolved 2026-11-13, see CHANGELOG.md L15158.
- `constituent-group-entry-host-current` — **Skip the first constituent
  pull of each group.** Added 2026-11-12. `emit_coalesced_updates`
  (cap_shared.py) starts every suite function with the host copy stale,
  so the first run of CPU users in a group pulls the whole constituent
  array, although the host cap's `exit data copyout` after the previous
  group call and `enter data copyin` before this one leave host and
  device equal.
  cam4: ~4 of ~25 whole-array transfers per step (the pull before
  `prescribed_ozone`, the timestep_init groups, ...). Needs a per-identity
  "host current at entry" flag passed into the shared core (used by every
  residency kind), set for `lc_constituent_array` when the host cap syncs
  the group call. Tests: `test_gpu_data_coalescing.py`; cap_oracle; GPU
  regression.
  Update 2026-11-24 (backlog review): small now: cam4's run groups have no
  constituent pulls left (their CPU readers were ported). One redundant pull
  remains: `update self(const_array)` in `cam4_init_physics_before_coupler`
  right after the host cap's `enter data copyin`. Suites with CPU constituent
  readers would still pay it per group.
- `constituent-residency-across-groups` — **Keep the constituents on the
  GPU across consecutive group calls (performance).** Added 2026-11-12 from
  perf12. Since the cam4 NaN fix (`constituent-device-residency`) the host
  cap enters `lc_constituent_array` before and exits it (`copyout`) after
  every group call, because SE/MPAS dynamics coupling calls ported schemes
  (`qneg`, `geopotential_temp`) directly between groups. That costs a
  whole-array round trip per group: perf12 (MPAS cam4 GPU)
  `phys_timestep_init` went 0.74 -> 1.58 s/simulated day (perf10 -> perf12)
  while `phys_run1`+`phys_run2` dropped 54.1 -> 48.0. Idea: one enter at
  the first group call of a span and one exit at the last, where no host
  code between the calls touches the constituents -- e.g. from the
  timestep_init groups through `physics_before_coupler`. In CAM-SIMA
  (`control/cam_comp.F90`, `physics/utils/phys_comp.F90`) nothing in CAM
  runs between `cam_ccpp_physics_timestep_initial` and `phys_run1`, but the
  NUOPC driver gets control back in between (`cam_timestep_init` and
  `cam_run1` are separate calls), and the coupler/surface models run
  between `phys_run1` and `phys_run2` (`cam_import` may set constituent
  surface fluxes or the constituents themselves); `d_p_coupling` and
  `p_d_coupling` stay outside any span. Steps: audit every host path
  between the candidate group calls (including the null dycore's
  `physics_read_data` in `phys_timestep_init`, before the timestep_init
  groups); decide where the span is declared -- generator knowledge of the
  host's call order would be host knowledge in xdsl-ccpp, so probably a
  neutral host input (an option or metadata naming the group sequence) or
  host-side enter/exit calls the cap exposes; then span-based
  enter/exit in `_inject_constituent_step_syncs`. Measure first with an
  `acc_time` perf run: which of the new timestep_init syncs (the two
  enter/exit pairs, `update self/device(const_array)`) dominates. Related:
  `constituent-group-entry-host-current`.
- `constituent-residency-from-source` — **Let a scheme's own directives
  manage the constituents' device copy.** Added 2026-11-02, alongside
  `constituent-device-residency` (whose first version decides residency
  automatically: the constituent array goes on the device unless a CPU
  scheme writes it; CPU readers get an `update self`). Alternative kept
  in source code instead of in the generator or CAM-SIMA configuration: a
  small residency scheme in the suite whose phases hold the data
  management -- init `!$acc enter data create(q)`, timestep_init `update
  device(q)`, timestep_final `update self(q)`, final `exit data
  delete(q)` -- on its constituent-array argument (an `enter data` on a
  dummy maps the actual memory, the framework's array). Generator work:
  - the classifier treats an `enter`/`exit data` (and phase-level
    `update`) in a lifecycle routine as "this scheme manages the
    variable's device copy from this phase on", a classification beyond
    today's per-call device/either;
  - precedence: such a variable gets no generator `enter`/`exit data`
    (they would fight); the generator still emits `update self` before
    CPU readers inside groups, which the scheme cannot know about;
  - the scheme's `.meta` declares the constituent array in every phase
    (no `memory_space`).
  Weakness: the sync timing is host knowledge. The scheme's `update
  device` runs at physics timestep_init; if the host changes the
  constituents on the CPU after that and before the run group (coupler,
  after-coupler work, depending on configuration), the device copy is
  stale with no error. The generator's host-cap syncs around the group
  are placed by construction; a residency scheme is only as correct as
  its placement in the suite. Both can coexist: an explicit residency
  scheme overrides the automatic rule for its variables.
- `gpu-ddt-deep-copy-residency` — **Device residency for derived-type
  arguments with allocatable components. Not planned (2026-11-02).**
  Decision: xdsl-ccpp never moves derived-type data; the scheme moves
  its own, in its CCPP entry point (one level above the library it
  wraps), as RRTMGP's wrappers (`rrtmgp_*_gas_optics_run`,
  `rrtmgp_*_rte_run`) and PUMAS's `micro_pumas_tend` already do. Which
  components are allocated and needed, and the attach order, is the
  scheme author's knowledge; inferring it in the generator is complex
  and its bugs (partially-present errors, stale components) are the
  hardest to find. Cost: per-call transfers of those objects. If that
  matters, the scheme adds `enter data` in its init/timestep_init and
  `exit data` in final, so the per-call clauses find the data present;
  still no generator work. The generator rejects `memory_space =
  device` on a derived-type argument (`acc-derive-memory-space`).
  Original proposal, kept for reference: found 2026-10-28 while scoping
  a GPU PUMAS test. The GPU passes handle a derived type only through its
  members as host variables (`phys_state%T` etc., via
  `_build_ddt_resolution_maps` in `gpu_ccpp_cap_pass.py`); a whole
  derived-type argument gets no residency. Making one resident takes a
  deep copy: `enter data copyin(x)` of the parent, then `enter data` of
  each allocated component (attach), the reverse on exit, and `update`
  of individual components where the host reads or writes them (e.g.
  diagnostics). Motivating case: PUMAS's `micro_proc_rates`
  (`proc_rates_type`, `micro_pumas_diags.F90`, 119 allocatable
  components), produced by `micro_pumas_ccpp` and read by later schemes.
  `micro_pumas_tend`'s own data region `copyin`s it and `copyout`s its
  components every call; with the parent and components already present
  those clauses would move nothing. Needs: which components are
  device-resident, derived from clauses on the components at the entry
  point (as `micro_pumas_tend` writes them today,
  `copyout(proc_rates%qcsevap, ...)`) by `acc-derive-memory-space`
  rather than declared in `.meta`, the component list from the type's definition (the
  `.meta` DDT table, or fparser2 on the defining module), the generated
  enter/exit/update sequences for `--directive acc` and `omp`
  (`target enter data map(to:)` per component), and a GPU test that
  checks the data (an example scheme passing a DDT with allocatable
  components between two device schemes and a host scheme). Also
  covers OpenACC's lack of automatic deep copy for pointer components;
  allocatable-only first. Not needed for a first GPU PUMAS test (PUMAS
  copies its own data); needed for PUMAS to stay resident with its
  neighbours, alongside `constituent-device-residency`. Phase 2, for
  `gpu-fphystest-rrtmgp`: nested and polymorphic components (rte-rrtmgp's
  `class(ty_optical_props_arry)` inside the `*_ccpp` wrapper types, e.g.
  `lw_optical_props_clrsky%optical_props%tau`), which the RRTMGP
  wrappers deep-copy by hand today (`rrtmgp_lw_rte.F90`).

## GPU-enabling whole FPHYStest configurations

Goal (2026-10-28): run a whole FPHYStest suite on the GPU with its data
**resident within the physics run**: one transfer in at physics entry,
one out at exit, and `update self` only where a host consumer needs a
value (history output from the diagnostics schemes, which the existing
divergence routing in `generate-gpu-data` already emits). The dycore and
coupler stay on the CPU, so the entry/exit transfers remain. Acceptance:
the Physics Check against the testmod's snapshot passes (within the
cross-compiler tolerance, `nvhpc-ncdata-roundoff`), and an
`NV_ACC_NOTIFY=2` (or nsys) audit shows no host/device transfers between
entry and exit other than the diagnostics' `update self`.

Update 2026-11-24 (backlog review): every per-step scheme of all three
suites is now ported; what is left per suite is the transfer audit (see
each item). Original text (2026-10-28) follows.

PUMAS and RRTMGP then ran every scheme on the CPU as far as the cap was
concerned: no `.meta` in either suite declares `memory_space = device`.
The GPU code that exists sits below the CCPP interface and moves its own
data per call. Kessler is partly there: its two physics schemes are
device-resident, and the cap syncs around the CPU schemes between them. No `.meta` file needs to change for this goal: residency
is derived from the Fortran source's OpenACC clauses
(`acc-derive-memory-space`), so the scheme work is adding OpenACC to the
`.F90` only.

- `gpu-fphystest-pumas` — **PUMAS FPHYStest
  (`cam/outfrq_pumas_derecho`, `suite_pumas.xml`, 18 schemes) fully
  GPU-resident.** PUMAS (the ESCOMP/PUMAS submodule,
  `schemes/pumas/pumas`, tag `pumas_cam-release_v1.41`) has ~170
  `!$acc parallel` regions one call below `micro_pumas_ccpp_run`, and
  one large `copyin`/`copyout` data region over `micro_pumas_tend`;
  every other scheme in the suite is CPU-only. The suite cap has no
  unit or kind conversions (checked 2026-10-28), so
  `gpu-conversion-residency` is not needed unless a port adds one.
  All ESCOMP/PUMAS changes for this work collect on one local submodule
  branch, `props-device` (off the pin `e7377ae`; user, 2026-11-12):
  `pumas-module-props-device`, `pumas-proc-rates-residency` and the
  optional wrapper directives of step 3, `avg_diameter`'s `!$acc routine
  seq`, and the reflectivity rewrite (`13cd79d`, cherry-picked
  2026-11-12: the user needs CPU/GPU bit-for-bit now;
  `pumas-refl-single-division-upstream`).
  Steps, in order:
  1. `gpu-pumas-testmod` — PUMAS's own kernels on the GPU, cap
     unchanged. Done (CHANGELOG.md L14975): GPU test bit-for-bit with the
     nvhpc CPU test (xdsl80gpu, xdsl81gpu).
  2. `pumas-module-props-device` — PUMAS's module-level props resident
     (upstream, ESCOMP/PUMAS).
  3. Residency of `micro_pumas_ccpp_run`'s arguments. Done by the
     generator, not by directives in the wrapper: since
     `acc-copy-residency` (CHANGELOG.md L14606, 2026-11-08, "Residency
     through callees") an entry point with no OpenACC of its own takes
     each array it passes bare to a callee from that callee's
     directives (one call level; `micro_pumas_tend`'s data region).
     Result in the pumas GPU cap (xdsl81gpu): 97 arguments device, no
     syncs; 4 host (`relvar`, `accre_enhan`, `rndst`, `nacon`), one
     `update self` before the call.
     2026-11-12: the 4 are device too (CHANGELOG.md L15078: a mapped
     array passed to a call inside its data region is not a host use),
     so the `update self` is gone. Left, optional: an explicit
     `!$acc data present(...)` in `micro_pumas_ccpp_run`
     (ESCOMP/PUMAS) would make the residency visible in the wrapper
     itself and drop the one generator dependence on reading
     `micro_pumas_v1.F90`; no data-movement gain.
  4. `micro_proc_rates`: done 2026-11-12 (`pumas-proc-rates-residency`,
     CHANGELOG.md L15120); allocating it once is `pumas-proc-rates-allocate-once`.
  5. `constituent-device-residency` (done 2026-11-13) — PUMAS's main inputs (cloud
     liquid/ice, number concentrations, rain, snow, graupel) are
     constituents, copied per device call today.
  6. `gpu-port-pumas-interface-schemes` (done 2026-11-12, CHANGELOG.md
     L15030) and
     `gpu-port-shared-utility-schemes` — the CPU schemes around PUMAS.
  7. Validation per the acceptance criteria above; tolerance per
     `pumas-ncdata-diffs` (its snapshot is intel-made).

  Optional: `gpu-ci` to keep it working.
  Update 2026-11-24 (backlog review): every per-step scheme in
  `suite_pumas.xml` has `!$acc` (steps 1-6 done). Left: the step-7 transfer
  audit, the ESCOMP/PUMAS PR (`pumas-module-props-device`), optional
  `pumas-proc-rates-allocate-once`.
- `gpu-fphystest-rrtmgp` — **RRTMGP FPHYStest
  (`cam/outfrq_rrtmgp_derecho[_gpu]`, `suite_rrtmgp.xml`, 40 calls / 38
  schemes) fully GPU-resident.** Further along than PUMAS in one way: a
  GPU testmod exists and passes (s34a). Only 4 schemes have OpenACC
  (`rrtmgp_{lw,sw}_gas_optics`, `rrtmgp_{lw,sw}_rte`), each wrapping
  the rte-rrtmgp kernels (`schemes/rrtmgp/ext`, earth-system-radiation
  v1.9.2) in hand-written deep-copy data regions; the other 34 are
  CPU-only. No unit or kind conversions in the suite cap (checked
  2026-10-28). Heavier than PUMAS: the data passed between schemes are
  rte-rrtmgp objects with nested, polymorphic components, and the
  shortwave diagnostic subcycle is a loop holding host schemes. Steps:
  1. `rrtmgp-wrapper-acc-trigger` — settle the build-flag question
     first.
  2. `acc-derive-memory-space` — done 2026-11-02: the wrappers'
     plain-array arguments from their existing data clauses (copy
     clauses: device only where another scheme keeps the variable on the
     GPU).
  3. The rte-rrtmgp objects (`ty_gas_concs_ccpp`,
     `ty_gas_optics_rrtmgp_ccpp`, `ty_optical_props_*_ccpp`,
     `ty_source_func_lw_ccpp`, `ty_fluxes_*_ccpp`) stay with the
     wrappers, which deep-copy them by hand today; residency across
     wrappers, if profiling asks for it, is scheme-side `enter`/`exit
     data` in their init/final (`gpu-ddt-deep-copy-residency`, not
     planned).
  4. `constituent-device-residency` (done 2026-11-13) — the gas concentrations come from
     constituents.
  5. `suite-cap-loop-gpu-sync` — syncs for host schemes inside the
     subcycle loop (and `package-cap-loop-gpu-sync` for the composite
     package-cap variant).
  6. `gpu-port-rrtmgp-wrapper-schemes` and
     `gpu-port-shared-utility-schemes`.
  7. Validation per the acceptance criteria above, for both the XML and
     the composite (package-cap) suites.

  Optional: `gpu-ci`.
  Update 2026-11-24 (backlog review): all schemes ported; step 1 moot
  (`rrtmgp-wrapper-acc-trigger` obsolete), step 5 done
  (`suite-cap-loop-gpu-sync`, CHANGELOG.md L14633). Left: the optional
  `rrtmgp-flux-object-residency` / `rrtmgp-gas-concs-device-vmr` and the
  transfer audit for the XML and package-cap suites.
- `gpu-fphystest-kessler` — **Kessler FPHYStest
  (`cam/outfrq_kessler_derecho_gpu`, `suite_kessler_test.xml`, 16
  schemes) fully GPU-resident.** The smallest of the three and the
  natural first target. Today only `kessler` and `kessler_update` run on
  the device (their `.meta` declares `memory_space = device`); the other
  14 are CPU-only. The generated suite cap (checked 2026-10-28,
  `--directive acc`) therefore does about 30 `update self`/`update
  device` per step, one pair around each CPU scheme, plus a per-call
  `copy` of `qv`/`qc`/`qr` around `kessler_run`. No unit or kind
  conversions, so `gpu-conversion-residency` is not needed. The only
  derived-type argument is the constituent properties
  (`geopotential_temp_run`'s `cprops`), read-only host data; port
  `geopotential_temp` without putting it on the device (as for `qneg`,
  see `gpu-port-shared-utility-schemes`), so
  `gpu-ddt-deep-copy-residency` is not needed either.

  Order (decided 2026-10-28): build the fast test loop from the general
  scheme I/O capture generator rather than a Kessler-specific harness,
  so every later step is checked in minutes on a GPU node, with the
  CAM-SIMA regression only at milestones.
  1. `gpu-sync-intent-aware` — done 2026-10-31 (CHANGELOG.md L13758).
  2. Capture gaps — done 2026-11-01 (CHANGELOG.md L13800): constituent
     properties captured, local captures from a CAM-SIMA run; 14 of the
     16 schemes replay from one capture on CPU and GPU.
  3. `acc-derive-memory-space` — done 2026-11-02 (CHANGELOG.md L13862):
     ported schemes need no `.meta` change; the Kessler `.meta` files no
     longer declare `memory_space` (s44a passed).
  4. `gpu-port-shared-utility-schemes`, Kessler's 12: the 10 state
     converters (`calc_exner`, `temp_to_potential_temp`,
     `potential_temp_to_temp`, `calc_dry_air_ideal_gas_density`,
     `wet_to_dry_*`, `dry_to_wet_*`), `qneg` and `geopotential_temp`.
     Each port checked by per-scheme replay on the GPU; cross-scheme data
     movement by FPHYStest against the CPU snapshots, localized with
     dropsonde's CPU-vs-GPU comparison (`kessler_cpu_gpu`) while the
     cap still syncs to the host around most schemes.
  5. `dropsonde-cuda-gdb-device-read` — once enough schemes are ported
     that data stays on the GPU between them, dropsonde (host memory
     only) stops seeing it; read device copies through cuda-gdb.
  6. `constituent-device-residency` (done 2026-11-13) — `qv`/`qc`/`qr` and the whole
     array `qneg` takes. Riskiest step (a missed sync gives silently
     wrong values); localized with dropsonde's device reads (step 5).
  7. Validation per the acceptance criteria above, on every Kessler GPU
     testmod: FPHYStest, `se_cslam_gpu` and `se_cslam_multitape_gpu`,
     `kessler_mpas_derecho[_history]_gpu`, and the composite package-cap
     pair (`outfrq_kessler_composite_pkgcap_derecho_gpu`). Also run
     these after steps 1 and 4 as milestones.

  Testing split (decided 2026-11-02): per-scheme replay for a scheme's
  numerics; the CAM-SIMA regression for cross-scheme data movement, with
  dropsonde to find the first diverging call. A standalone group replay
  (`scheme-io-capture-group-replay`) was dropped from this plan: it would
  need MPI (qneg's summaries) and `cam_history` stand-ins (the
  diagnostics schemes), against the point of a simple unit test.

  `sima_state_diagnostics` and `kessler_diagnostics` stay on the host
  (history output) and keep an `update self` before them throughout.

Supporting items (not tracked elsewhere):
  Update 2026-11-24 (backlog review): every non-diagnostics scheme in
  `suite_kessler_test.xml` has `!$acc` (step 4 done). Left: the step-7 transfer
  audit (`NV_ACC_NOTIFY`, physics entry to exit) and
  `dropsonde-cuda-gdb-device-read` (arguably moot after the 2026-11-02 testing
  split).

- **ID: `gpu-sync-intent-aware`. Resolved (2026-10-31)** -- CHANGELOG.md L13758.

- **ID: `acc-derive-memory-space`. Resolved (2026-11-02, PR #187)** -- CHANGELOG.md L13862.

- `example-gpu-build-flags` — **The OpenACC examples' GPU builds probably
  never ran on the GPU.** Found 2026-11-02 while testing
  `examples/kessler_omp`. With `-DARCH=GPU` and nvfortran,
  `examples/kessler` (`kessler_apply_arch_flags`) and `examples/advection`
  compile with `-mp=gpu` (OpenMP) and never `-acc`, and link with neither
  (flags.make/link.txt of a configured tree). nvfortran ignores `!$acc`
  without `-acc`, so their kernels and the caps' OpenACC directives most
  likely ran on the host and the GPU tests (`ctest_kessler_parity` on GPU,
  `ctest_kessler_cpu_gpu_parity`, `run_cpu_gpu_parity.sh`) compared host
  results. For `kessler_omp` the same missing link flag made every target
  region fall back to the host silently (`OMP_TARGET_OFFLOAD=MANDATORY`:
  "Could not run target region on device 0"; nsys: no CUDA kernels);
  fixed there with `target_link_options(-mp=gpu)` and MANDATORY on its
  GPU tests. To do: compile and link the OpenACC examples with `-acc`
  (plus `-mp=gpu` where hand-written OpenMP drivers need it), confirm
  kernels run (`NV_ACC_NOTIFY`/nsys), then fix what breaks once they do
  (the known `kessler_hand.exe`/C++ drivers "PRESENT clause was not
  found" cases). Not related to CAM-SIMA, whose GPU builds use `-acc`.
- **ID: `omp-derive-memory-space`. Resolved (2026-11-02, PR #188)** -- CHANGELOG.md L13916.
- **ID: `gpu-pumas-testmod`. Resolved (2026-11-12)** -- CHANGELOG.md L14975.
- **ID: `pumas-nvhpc-optimized-cpu-snapshot`. Resolved (2026-11-12)** -- CHANGELOG.md L15005.
- `eddy-diffusivity-adjustment-gpu-coverage` — **The GPU port of
  `eddy_diffusivity_adjustment_above_pbl` is not exercised by any test.**
  Added 2026-11-06. The scheme was ported to OpenACC (one `parallel loop
  collapse(2)` over columns and interface levels), but its whole loop sits
  under `if (kv_freetrop_scale /= 1 .or. (kv_top_scale /= 1 .and.
  kv_top_pressure > 0))`, and every test case runs with the namelist
  defaults (`kv_freetrop_scale = 1`, `kv_top_scale = 1`, `kv_top_pressure =
  0`): the uw_vdiff capture (c04d) replays "pass" with no kernel launched
  (`gpu_kernels.txt`: CPU-ONLY 0), and the model never runs the code.
  Wanted: a capture with non-default values that takes both branches
  (e.g. `kv_freetrop_scale = 0.5`, `kv_top_scale = 0.0` as in WACCM,
  `kv_top_pressure = 1000.0`), replayed CPU and GPU; such a run differs
  from the uw_vdiff snapshot, so the case needs `ncdata_check_err =
  .false.` (edited in place in `user_nl_cam`, not added twice), or a
  testmod of its own.
- `vertical-diffusion-sponge-layer-gpu-coverage` — **The GPU port of
  `vertical_diffusion_sponge_layer` is not exercised by any test.** Added
  2026-11-06. Its run phase adds `diff_sponge_fac * kvm_sponge(k)` to the
  top levels of `kvm` only if init allocated `kvm_sponge`, which it does
  only for `diff_sponge_fac > 0` (profiles chosen by `ptop_ref`, WACCM or
  CAM7 MT/LT tops). The F2000_C4 and cam4 replays pass with no kernel
  launched (CPU-ONLY 0). Wanted: a capture with `diff_sponge_fac > 0`
  (init replayed first, `scheme-io-capture-module-state-setup`), replayed
  CPU and GPU; like `eddy-diffusivity-adjustment-gpu-coverage`, the run
  then differs from its snapshot (`ncdata_check_err = .false.`). Both
  could share one capture.
- `gpu-mpascp-campaign` — **Next sustained GPU campaign (planned
  2026-12-04): convection_permitting (QP_MPASCP) on the GPU, ahead of the
  rest of cam5.** Status at planning: 45/86 convection_permitting physics
  schemes ✅ (`GPU_SCHEME_STATUS.md`, 2026-12-03); cam5 96/110. The nvhpc
  CPU baselines in `20261202-2b1cb4f-nvhpc` use the accel/ RRTMGP kernels
  (xdsl194n) and the GPU matches them bit-for-bit (xdsl194gpu); capture
  c26n (accel kernels) is the replay data. Why MPASCP first: tier 1 brings
  ~30 schemes onto the GPU in a few days (each CPU-only scheme between
  GPU schemes forces transfers); TEMPO is already ported upstream (PR #40);
  cam5's remainder is heavy (`park_macrophysics` + detrain/save_*,
  `uw_convect_shallow`, `bretherton_park_diff`,
  `vertical_diffusion_pressure_coordinates`, `ndrop_bam_ccpp`,
  `nucleate_ice_ccpp`, `compute_cloud_fraction_two_moment`; easy only
  `beljaars_add_wind_damping_rate`, `pumas_downstream_exports`, maybe
  `prescribe_lower_boundary_conditions`) and fits a later campaign with cam7.
  Order:
  1. Wrap up c26n (replays done 2026-12-04: CPU and GPU fail the same
     expected set, plus GPU-only `lw_Ds` noise on call 5), commits (outfrq_analy_ic_mpascp
     `RRTMGP_KERNELS=accel` testmod, RRTMGP group A, MMM option A, BACKLOG).
  2. Tier 1, small loops, no external package (~2-3 days, 45 -> ~75/86):
     `utilities/state_converters.F90` -- `dry_to_wet_`/`wet_to_dry_`
     `cloud_ice`, `snow`, `graupel` and all `*_number_concentration`
     variants (ice, liquid, rain, snow, graupel), `temp_to_virtual_temp`,
     `calc_air_ideal_gas_density`, `calc_atmosphere_layer_thickness`
     (siblings `dry_to_wet_rain`/`_cloud_liquid_water`/`_water_vapor`,
     `calc_dry_air_ideal_gas_density` are the pattern);
     `mmm/mmm_physics_compat.F90` -- `compute_hydrostatic_upward_air_velocity`
     (+ `_at_interface`), `geopotential_height_wrt_sfc_to_msl`
     (+ `_at_interface`), `lw_`/`sw_heating_rate_to_air_potential_temperature_tendency`,
     `mmm_physics_compat`, `mmm_physics_accumulate_tendencies`,
     `mmm_physics_to_coupler`, `mmm_physics_persist_states`,
     `compute_characteristic_grid_length_scale`;
     `mmm/cldfra_xu_randall.F90`. CPU+GPU replays (c26n), then
     `nvhpc gpu tests=outfrq_analy_ic_mpascp compare=20261202-2b1cb4f-nvhpc`.
  3. Tier 2 (`tempo-nvfortran-pointer-init` already committed): `tempo-gpu-pr40`
     (2-4 days; no bit-for-bit validation recorded upstream).
  4. Tier 3 decision after a QP_MPASCP GPU perf run: the MMM packages
     (`schemes/mmm/mmm_physics`, no OpenACC today: `bl_mynn` +
     `bl_mynn_subroutines` 7.8k lines, `cu_ntiedtke` 3.6k, `sf_mynn` 2.2k,
     `bl_gwdo` 650, plus their `_compat`/`_compat_pre` wrappers; check
     first whether MPAS-A or UFS has GPU MYNN/Tiedtke) vs cam5's heavy
     schemes. `aerosol_optics` (shared with cam7) also left.
- `pumas-module-props-device` — **ESCOMP/PUMAS: make `mg_*_props`
  device-resident once.** Add the six `MGHydrometeorProps` module
  variables to the existing `!$acc declare create(...)`
  (`micro_pumas_utils.F90:289`) and `!$acc update device(...)` (`:390`,
  after they are set). Flat type, set only at init; `micro_pumas_tend`'s
  `copyin` then finds them present. Bit-for-bit; also applies to
  ESCOMP/CAM. Small gain.
  Code done and verified 2026-11-12: PUMAS commit `eb7078a` on the
  submodule branch `props-device` (see `gpu-fphystest-pumas`). The
  `copyin(mg_*_props)` in `micro_pumas_tend` and `pumas_post_main` stay;
  they now find the data present. GPU test s60
  (`SMS_Ln2...cam-outfrq_pumas_derecho_gpu`, xdsl-ccpp `main` 72f4788):
  RUN and MEMLEAK PASS, history file cprnc "IDENTICAL" against the nvhpc
  CPU baseline `20261109-efc0937-nvhpc`. Left: the ESCOMP/PUMAS PR (one
  PR from `props-device` with the other PUMAS GPU changes).
  Update 2026-11-24 (backlog review): code is eb7078a on `props-device`, pushed
  to johnmauff/PUMAS; no ESCOMP/PUMAS PR yet.
  Update 2026-12-02: `props-device` now also has 8774976 (contact_freezing
  race: `private(nslip, ndfaer)`) and a2f4ada (`proc_rates_device_copyout`);
  CHANGELOG.md L17725. The race fix is an upstream bug (same code in
  `escomp/main_cam`), independent of the rest and applies cleanly there:
  send it as its own small PR first. a2f4ada only makes sense with a6a4199;
  squash them for the PR.
- **ID: `pumas-proc-rates-residency`. Resolved (2026-11-12)** -- CHANGELOG.md L15120.
- `pumas-proc-rates-allocate-once` — **ESCOMP/PUMAS: allocate the
  `proc_rates` DDT once, not every step.** Added 2026-11-12 (follow-on to
  `pumas-proc-rates-residency`). Today `micro_pumas_ccpp_run` allocates all
  119 components every call (`micro_pumas_ccpp.F90:516`, the `REMOVECAM`
  note calls it "a performance hit") and `micro_pumas_ccpp_timestep_final`
  frees them; in a GPU build each call also creates and deletes their
  device copies (`proc_rates_device_create/_copyout`; copyout since
  2026-12-02, the host reads the results). Not measured yet --
  do it only if a profile shows the churn (nvhpc pools device memory, so
  the device side is likely cheap; the host allocate/free of 119 arrays
  per step is the part to time). Obstacles:
  - Size: `micro_ncol` is `microphysics_horizontal_loop_extent`, a
    run-time loop extent; init has no horizontal dimension. Either add one
    to `micro_pumas_ccpp_init` (new argument, standard name, CAM-SIMA host
    variable), or allocate lazily in the run -- allocate when not
    allocated or when the shape changed, free in `_final` -- which also
    covers CAM's varying `ncol` (no `REMOVECAM` switch needed).
  - Intent: `micro_proc_rates_out` is `intent(out)` in the run, which
    frees every allocatable component on entry; it must become `inout`
    (`.F90` and `.meta`) for the allocation to survive between calls.
  - Device copies: with the allocation kept, create them once with it and
    delete them in `_final` (no per-call create/delete). That is also what
    `gpu-history-accumulate`'s todo for the process rates needs (device
    copies alive until the diagnostics run).
  - Replay: as `inout`, the capture records `proc_rates` before the call
    too (`in/` group), so pumas needs a recapture, and the driver's
    back-to-back run calls then reuse one allocation.
  Bit-for-bit expected (no arithmetic changes). Goes on the PUMAS branch
  `props-device` with the ESCOMP/PUMAS PR, or after it.
- `pumas-sedimentation-caller-scratch` — **ESCOMP/PUMAS: sedimentation
  scratch owned by `micro_pumas_tend`, one set per GPU queue.** Added
  2026-12-01 (from the cam5 run-to-run GPU hunt; not a correctness fix).
  `Sedimentation`, `Sedimentation_implicit` and `implicit_fall`
  (`micro_pumas_v1.F90` ~4614/4732/4865) map their automatic scratch arrays
  (`dum1`, `faloutx`; `dum_2D`, `flx`, `precip`; `dz`, `qm`, `dd`) with
  `enter data create ... async(queue)` / `exit data delete ... async(queue)`
  on every call: 10 calls per PUMAS call, 2 or 4 runtime directives each,
  while the five species run concurrently on queues 101-105. Correct under
  the OpenACC rules (an async delete unmaps at once and frees only when the
  queue is done, so the next call's create gets fresh memory); the c22a/c22b
  captures (2026-12-01) show the PUMAS physics outputs bit-identical across
  runs with five queues. Change: declare per-queue scratch in
  `micro_pumas_tend` with a species index (`sed_dum1`, `sed_falout`,
  `sed_dum`, `sed_flx`, `sed_precip`, `sed_dz`, `sed_qm`, `sed_dd`; `(...,5)`,
  `SED_L/I/R/S/G`), add them to its existing `!$acc data create(...)` (~1222)
  and pass each queue's contiguous slice to the three routines as dummies
  (mass and number calls of one species share a queue, so share a set);
  drop the per-call enter/exit data. Removes ~20-40 OpenACC runtime calls
  per PUMAS call (runtime overhead dominates the GPU scheme time, perf32).
  Rejected alternative: per-column `private` arrays in `Sedimentation` --
  run-time-sized privates cost a per-launch allocation and local memory.
  Bit-for-bit expected (kernel bodies unchanged); check with the PUMAS
  CPU+GPU replays (`implicit_fall` paths need `micro_mg_implicit_fall_in =
  .true.`; cam5 uses .false.) and a cam5 GPU test. Do it only if a profile
  shows the directives matter.
- **ID: `gpu-port-pumas-interface-schemes`. Resolved (2026-11-12)** -- CHANGELOG.md L15030.
- **ID: `gpu-port-kessler-energy-utilities`. Resolved (confirmed 2026-11-24)** -- atmospheric_physics 073d5e1; in `GPU_SCHEME_OBJS`, ✅ in CAM-SIMA `GPU_SCHEME_STATUS.md`.
- `gpu-port-check-energy-chng` — **Resolved (2026-11-19)** -- CHANGELOG.md L16400.
- `gpu-port-dme-adjust` — **Resolved (2026-11-16; ported 2026-11-06)** -- atmospheric_physics `9fd5ebd`; replay CPU+GPU and the GPU FPHYStest pass bit-for-bit. CHANGELOG.md L15832.
- `cloud-optical-properties-drop-ppgrid` — **Resolved (2026-11-18)** -- CHANGELOG.md L16159 (Stage 0 of `gpu-port-rk-stratiform`).
- `gpu-port-wv-saturation` — resolved 2026-11-13, see CHANGELOG.md L15235.
- **ID: `pumas-refl-cpu-gpu-diffs`. Resolved (2026-11-11)** -- CHANGELOG.md L14838.
- `pumas-refl-single-division-upstream` — **Upstream the PUMAS reflectivity
  rewrite.** Added 2026-11-11 (from `pumas-refl-cpu-gpu-diffs`). The local
  edit in the PUMAS submodule (`micro_pumas_v1.F90`, ice and snow terms of
  the radar-reflectivity loop: `*1.e4_r8` with one division instead of
  `/icldm*1000/0.1`) makes the nvhpc CPU and GPU reflectivity diagnostics
  bit-for-bit and removes two divisions per point. Needs an ESCOMP/PUMAS PR
  (answer change: those 5 diagnostics, by rounding, on every compiler) and
  the PUMAS submodule bump in atmospheric_physics; until then the edit
  lives only in this working tree.
  Deferred by the user 2026-11-11. Worked out then: there is no
  `johnmauff/PUMAS` fork yet (create one on GitHub). PR base: ESCOMP/PUMAS
  `main_cam` (default; 27f3a55), two answer-changing PRs (#80, #82) ahead
  of the submodule pin e7377ae (`pumas_cam-release_v1.41`), with the
  reflectivity lines identical, so the edit cherry-picks cleanly. Plan:
  in the submodule rename `origin` to `escomp`, add the fork as `origin`;
  commit the edit on a branch off the pin (`refl-single-division`, for
  local builds), cherry-pick onto `escomp/main_cam`
  (`refl-single-division-pr`), push, open the PR against `main_cam`. Keep
  the local pin (moving to `main_cam` would change answers). PR text:
  not bit-for-bit in general -- the 5 reflectivity diagnostics change by
  rounding on every compiler, nothing feeds back; nvhpc CPU and GPU now
  agree (c07g 624/624). Pointing atmospheric_physics at the fork's branch
  needs a `.gitmodules` URL change: do it with the submodule-pointer
  updates.
  2026-11-12: also cherry-picked onto the PUMAS branch `props-device`
  (`13cd79d`) for CPU/GPU bit-for-bit there; it may go upstream with that
  branch's PR instead of alone (the user decides).
  Update 2026-11-24 (backlog review): the fork exists: the submodule's `origin`
  is johnmauff/PUMAS and `origin/props-device` is pushed (13cd79d is on
  `refl-single-division` and `props-device`). No ESCOMP/PUMAS PR yet.
- `zm-convr-init-gathered-outputs` — **Upstream the `zm_convr` output
  initialization.** Added 2026-11-11 (c07a replay). `zm_convr_run` now
  zeroes the intent(out) `mu`, `eu`, `du`, `md`, `ed`, `dp` over all
  columns (they were written only for the first `lengath`, and not at
  all when nothing convects). Local edit in the atmospheric_physics
  `xdsl-support` working tree, kept out of the `wv_saturation` PR by
  request; a small separate PR (bit-for-bit expected; confirm with a
  regression).
  Update 2026-11-24 (backlog review): committed as ecde9bb on `xdsl-support`
  (now inside an acc loop); only the upstream PR is left.
- `wv-sat-goffgratch-point-matches-vector` — **Per-point Goff-Gratch uses
  the vector expressions (answer-changing).** Done and verified 2026-11-28
  (CPU gnu/intel/nvhpc new baselines, GPU 35/35 bit-for-bit) -- CHANGELOG.md L17656.
  Open:
  1. Upstream PR to ESCOMP atmospheric_physics, when the user is ready
     (kit: `CAM-SIMA.xdsl-ccpp/upstream_prs/goffgratch/`).
  2. Once CAM's snapshots are regenerated with this change: revert the five
     temporary snapshot tolerances in CAM-SIMA testmods (18280b0) to 2e-15 --
     `outfrq_zm_derecho`, `outfrq_mcsp_derecho` (1e-5),
     `outfrq_rk_stratiform_derecho` (1e-9, plus its
     `cross_compiler_min_difference`), `outfrq_uw_vdiff_derecho`,
     `outfrq_microp_aero_bam_derecho` (1e-9).
- **ID: `capture-gpu-status-own-kernels`. Resolved (2026-11-11)** -- CHANGELOG.md L14950.
- **ID: `gpu-port-hack-convect-shallow`. Resolved (2026-11-11)** -- CHANGELOG.md L14909.
- **ID: `gpu-port-zm-convr`. Resolved (2026-11-18)** -- CHANGELOG.md L15944.
- **ID: `gpu-port-zm-conv-evap`. Resolved (2026-11-11)** -- CHANGELOG.md L14878.
- `gpu-port-cloud-water` — **Resolved (2026-11-19)** -- CHANGELOG.md L16464.
- `gpu-port-hb-diff-prepare-inputs` — **Resolved (2026-11-20)** -- CHANGELOG.md L16603.
- **Testing plan for the cam4 data-movement items** (user, 2026-11-20;
  applies to `gpu-cam4-unused-device-args`, `gpu-cam4-host-uses-in-device-schemes`,
  `gpu-cam4-host-scheme-syncs`, `gpu-run-local-suite-owned-alloc`,
  `gpu-constituent-view-copy-regions`). Status 2026-11-21: scheme batch
  done (xdsl118gpu 10/10), generator batch done incl. the constituent-view
  rule (xdsl119gpu 7/7 for the rule; full GPU regression xdsl120gpu
  pending); left: `compute_cloud_fraction` (unblocked 2026-11-28). Replays check a scheme's numerics
  CPU vs GPU from driver data; they cannot see the cap (syncs, residency,
  regions) or a host caller of a ported scheme. So:
  1. **Scheme batch** -- replays per item as it is done, then one GPU subset
     regression (cam4 SE + MPAS, D and non-D, plus the FPHYStest testmods of
     the touched schemes) vs the CPU baseline:
     - unused args removed (replays of the touched schemes; their drivers
       need regeneration or a hand patch since the interfaces change;
       `cap_oracle diff`: only the listed `update self` lines go);
     - `compute_cloud_fraction` qsat on the device: unblocked 2026-11-28
       (`wv-sat-goffgratch-point-matches-vector` done);
     - hack `pdel` (replay);
     - `diffuse_horizontal_momentum` timestep_init kernel (replay if the
       capture covers that phase, else the regression);
     - `rrtmgp_post` `flwds`: moved to `rrtmgp-flux-object-residency`
       (2026-11-20); `zm_convr` `lat`: to the generator batch. (The perturbation scheme's inner
       call and the unused arguments were done by rules A-C,
       CHANGELOG.md L16629.)
  2. **Generator batch** (xdsl-ccpp; affects every GPU cap) -- per item
     `pytest tests/unit` and `cap_oracle diff` on several GPU cases (cam4,
     rrtmgp, kessler: only the intended lines change; a CPU case: no
     change), then one full GPU regression (no CPU regression needed):
     - the `lat` no-pull across phases (`gpu-cam4-host-scheme-syncs`);
     - run-local allocations (`gpu-run-local-suite-owned-alloc`);
     - `check_only` constituent-view regions
       (`gpu-constituent-view-copy-regions`).
  3. **Constituent-view residency rule** (`gpu-cam4-host-uses-in-device-schemes`,
     ~0.25-0.45 s/day, the riskiest: wrong means stale constituents) -- its
     own full GPU regression, or last in the generator batch, so a failure
     points at it.
- `gpu-cam4-unused-device-args` — **Resolved (2026-11-21)** -- CHANGELOG.md L16629, L16750.
- `gpu-cam4-host-uses-in-device-schemes` — **Resolved (2026-11-24)** -- CHANGELOG.md L17099 (last piece; earlier L16727, L16704, L16629).
- **ID: `odv-col-aod-device-write`. Resolved (2026-11-24)** -- CHANGELOG.md L17052.
- `tracer-data-device-interpolation` — **Resolved (2026-11-24, `zi` fix; device interpolation deferred by the user)** -- CHANGELOG.md L17074. Reconfirmed 2026-11-28: now part of `gpu-dycore-boundary-residency` (plan `CAM-SIMA.xdsl-ccpp/tracer_data_device_plan.md`).
- `gpu-cam4-host-scheme-syncs` — **Resolved (2026-11-21)** -- CHANGELOG.md L16704, L16750.
- `gpu-run-local-suite-owned-alloc` — **RRTMGP's per-call scratch arrays
  are allocated and created on the device every step.** Added 2026-11-20
  (user; after `gpu-port-hb-diff-prepare-inputs`; same survey; the user put
  GPU memory-allocation work off on 2026-11-19, so this is to size before
  doing). The allocations are in xdsl-ccpp's generated interface code (the
  suite cap), not in RRTMGP: suite-owned variables dimensioned by a
  repeating-phase scalar (`nday`, which changes every radiation step) are
  "run-local" -- a local allocatable of the group's run function,
  `allocate` on each call and `deallocate` before return
  (`suitecap/suite_owned.py` `_is_run_local_var`, LazyAllocOp
  `is_run_local`), and for device residency an `!$acc enter data create`
  after the allocation and `exit data delete` before the deallocation
  (`suitecap/gpu.py`, the run-local create/delete method). cam4
  before_coupler: `t_day`, `pmid_day`, `pint_day`, `coszrs_day`,
  `alb_dir`, `alb_dif`, `toa_src_sw`, `sfac` -- 8 host allocations, 8
  creates and 8 deletes per call. `lw_Ds` (dimensioned by
  `columns_on_task`) is module-level and created once. Options: allocate
  once at the largest size (`columns_on_task` for `nday`) and pass
  `x(1:nday, :)` (only safe if every receiving dummy is assumed-shape --
  an explicit-shape dummy makes a temporary and a stale device copy,
  `reference_explicit_shape_dummy_gpu`); or grow-only reallocation
  (reallocate only when `nday` exceeds the current size). Size first: nsys
  per-call cost of the creates/deletes (the nvhpc pool allocator hides
  `cuMemAlloc`; ~13 + 8 us per create/delete pair measured in perf20 for
  scheme regions). Measured (perf20 nsys, rank 0, MPAS cam4, per simulated day, OpenACC data events attributed to the neighbouring scheme call; perf20 predates the xdsl107-110 ports): 800 enter/exit data events,
  ~6 ms (create/delete events themselves record no time; the host
  `allocate`/`deallocate` is not included) -- ~0.01 s/day, so probably not
  worth it for speed.
  **Attempt reverted (2026-11-21, CHANGELOG.md L16799):** kept the cap's
  allocations as module variables reallocated on a change of extents
  (`realloc_on_resize`). xdsl120gpu `SMS_D_Ln9.ne3pg3_ne3pg3_mt233.QPC4`
  `outfrq_se_cam4_gpu` aborted in `rrtmgp_sw_cloud_optics` (`ec_ice_optics_sw`):
  `bbari_b(:)` "partially present" against a size-0 present-table entry
  for `alb_dir` (`cam4_cap.F90` line 6256). On an all-night rank `nday = 0`;
  the zero-size allocation reserves no heap memory, its `enter data create`
  leaves a size-0 entry at that address, and kept across calls the heap
  later hands the address to another array. Per-call create/delete kept
  the entry short-lived. Package-cap segments use the same
  `realloc_on_resize` form with device residency for `nday` arrays, so
  they likely carry the same latent bug (check before relying on them on GPU).
- `gpu-constituent-view-copy-regions` — **Resolved (2026-11-21)** -- CHANGELOG.md L16779.
- `aerosol-objects-as-scheme-arguments` — **`ndrop_bam_ccpp` and
  `nucleate_ice_ccpp` read their aerosol data from host objects, so they
  have no replay and are hard to port.** Added 2026-11-20 (user asked why
  there is no capture). `capture_microp_aero_bam` skips both drivers
  (`test_ndrop_bam_ccpp.skipped`, `test_nucleate_ice_ccpp.skipped`): they
  `use` the CAM-SIMA host modules `aerosol_instances_mod`,
  `aerosol_properties_mod`, `aerosol_state_mod` (and `bulk_aerosol_state_mod`
  via `ndrop_bam.F90`), all in CAM-SIMA `src/aerosol/`, which pull in more
  host code (`radiative_aerosol`, modal/CARMA properties, `cam_abortutils`,
  `spmd_utils`). The deeper blocker: the aerosol data is not passed as
  arguments. `ndrop_bam_ccpp_run` (`schemes/microp_aero/ndrop_bam_ccpp.F90`
  ~L105-135) loops over `aerosol_instances_get_props/_get_state` to find the
  BAM model and passes the polymorphic `class(aerosol_properties)` /
  `class(aerosol_state)` objects on; the capture records only a scheme's
  arguments, so a replay could not reproduce the aerosol masses, numbers
  and properties even with the modules compiled. Options: (1) the BAM
  aerosol data as plain array arguments (mass and number per bin,
  properties as arrays), the object lookup moved to an interstitial or the
  host -- also matches atmospheric_physics' rule that schemes do not `use`
  host-model modules; a scheme-interface change needing upstream agreement;
  (2) a capture handler for the BAM aerosol state/properties plus building
  the host aerosol modules in the replay -- considerable work for one
  aerosol model. GPU: device code calling type-bound procedures on
  polymorphic objects is poorly supported by OpenACC/nvfortran, so option
  (1) is likely a prerequisite for porting `ndrop_bam` and `nucleate_ice`
  as well (the two large CPU schemes of microp_aero_bam / CAM5 / CAM7 next
  to the ported `compute_subgrid_vertical_velocity_clubb`,
  `scale_subgrid_vertical_velocity`, `dust_default_radii`).
- `gpu-rrtmgp-reset-fluxes-byband` — **Resolved (2026-11-21)** -- CHANGELOG.md L16838.
- `gpu-port-check-energy-gmean` — **Resolved (2026-11-19)** -- CHANGELOG.md L16400.
- `gpu-cap-present-regions` — **Fewer `!$acc data present(...)` regions
  in the generated caps.** Options 1 (one region per call) and 2 (regions
  only with `CCPP_GPU_PRESENT_CHECKS`, defined for DEBUG GPU builds)
  **resolved (2026-11-20)** -- CHANGELOG.md L16542. Open: option 3 -- once
  residency is guaranteed, schemes use `default(present)` without per-array
  clauses (their own entry data regions also wait at exit, see
  `gpu-async-queues`), and production caps emit nothing; the `present`
  clauses `gpu_ccpp_cap_pass.py` folds into its combined suite-call regions
  could then become `check_only` too.
- `gpu-widen-column-kernels` — **More parallelism in the expensive
  column-only kernels.** Added 2026-11-19 (user, from the perf20 nsys
  launch-shape analysis). perf20 rank 0 (~1,700 columns, launches of 128
  threads): after the launch-reduction items, column-only kernels (14
  blocks, at most 14 of the A100's 108 SMs) are ~33% of launches but ~70%
  of kernel time (0.59 of ~0.84 s/day); columns x levels kernels (~350
  blocks) are 53% of launches but short. Under MPS the six ranks per GPU
  already overlap these, so fewer ranks per GPU would not speed them up;
  widening them helps at any rank count. Three with a clear fix (all
  bit-for-bit):
  - `qneg_run` (`schemes/utilities/qneg.F90`), 648 launches x 182 us =
    118 ms: one gang per constituent (14 blocks), vector lanes walking all
    ncol*pver points. Make it one `collapse(3)` kernel (constituent x level
    x column, ~620k threads) clipping per point; the statistics
    (`print_qneg_warn = 'summary'` is the default, so they are needed)
    become `!$acc atomic` updates of `nvals_m(m)`/`worst_m(m)` by the rare
    offending points (fallback if nvfortran rejects an atomic `min` on a
    real: per-(m, k) partials, then an in-order reduction over k). Exact
    (integer counts, min, pointwise clip). Est. ~0.11 s/day.
  - `vertical_diffusion_diffuse_tracers_run`
    (`schemes/vertical_diffusion/diffusion_solver.F90`), 49 x 763 us =
    37 ms: one thread per column does coordinates + LU, then constituent by
    constituent (nonlocal PBL term, negative check/restore, surface flux,
    fixed UBC, back-substitution). Split: a column kernel for coordinates,
    LU, `rrho`, flux factor (already stored as (ncol, pver) arrays), then a
    `collapse(2)` columns x constituents kernel for the per-constituent
    body. `qtm` is not needed (it always equals `q0`: restore from `q0`);
    `lqtst` becomes a private scalar. Est. ~0.03 s/day. Check whether the
    scheme has a replay (the vdiff captures had a `ref_pres` issue).
  - McICA (`schemes/rrtmgp/rrtmgp_{lw,sw}_mcica_subcol_gen.F90`), 54 x
    ~1.9 ms = 102 ms: the random-number kernel is one thread per column
    drawing `changeseed + ngpt*nlay` KISS numbers in sequence (LW ~3,500).
    Per-(column, subcolumn) streams would change answers; instead jump
    ahead: thread (column, g) advances its column's stream by
    `changeseed + (g-1)*nlay` draws, then draws its `nlay` numbers. All four
    KISS components (`phys_utils/atmos_phys_kiss_rng.F90`) jump in log
    time: `s1` LCG mod 2^32 (affine power by squaring); `s2` xorshift
    (linear over GF(2): 32x32 bit-matrix powers, a table of
    `M^(nlay*2^j)`); `s3`/`s4` multiply-with-carry (with z = carry*2^16 + x,
    z' = 2^-16 * z mod (a*2^16 - 1): one modular power; seeds < 1e9 are
    below both moduli -- prove the reachable states stay in range). First an
    exhaustive integer unit test (jumped state == stepped state for many
    seeds and every offset used), then the kernel: LW ~218k threads drawing
    27 numbers each; `cdf(isubcol, idx, kdx)` writes coalesce with subcolumn
    fastest. Replays exist (c10a). Est. ~0.09 s/day.
  Order: `qneg`, `diffuse_tracers`, McICA. Next candidates by kernel time,
  not yet read: ZM `parcel_dilute` (250 x 469 us) and `geopotential_temp`
  (798 x 107 us), both vertical integrations (likely column-parallel only).
  Estimates are from perf20 per-launch times with five other ranks on the
  GPU (MPS); the next nsys run confirms. Test: replays CPU+GPU per scheme,
  GPU subset regression vs the CPU baseline.
- `gpu-async-queues` — **OpenACC `async` queues for physics (idea).**
  Added 2026-11-19 (user discussion; not planned). One queue for all
  physics keeps kernel order (bit-for-bit) and lets the host queue launches
  ahead instead of waiting after each (~2-3 kernels per scheme call today,
  median 2.8 us). Limits found: every structured data region waits at
  exit -- the cap's present regions (gone from production builds since
  `gpu-cap-present-regions` option 2, 2026-11-20) and also each scheme's own entry `!$acc data copyin/copy`
  region, so without option 3 (`default(present)` schemes) or async data
  constructs (check OpenACC/nvfortran support) only kernels inside one
  scheme overlap; plus cap `update` syncs, scalar results to the host,
  host code and MPI between schemes. Multiple queues for independent
  schemes could use xdsl-ccpp's argument/intent graph, but dependences the
  metadata does not show (module state, host-called schemes, DDT
  internals, RTE objects) make it optimistic, and a wrong assignment is a
  race. PUMAS already uses queues internally (`micro_pumas_v1.F90`); CLUBB
  has prior async work (user). First step: nsys gap analysis -- idle GPU
  time per rank inside vs between scheme data regions, and the scheme
  entry regions' enter/wait/exit cost (only the cap regions were counted).
  Rough gain if it pays: ~0.2-0.4 s/day.
- `gpu-kernel-launch-reduction` — **Fewer OpenACC kernel launches per
  physics step.** Added 2026-11-19 (user, after the perf20 nsys analysis).
  perf20 rank 0: 79,415 launches per simulated day (~1,650 per step); median
  kernel 2.8 us, p90 10 us, 1.1 s of GPU kernel time in total: with ~1,900
  columns per rank the kernels are launch-latency bound, and several patterns
  add a reduction copied to the host (a sync) per launch. Sources
  (launches/step, perf20):
  - `wv_saturation` vector qsat per level, ~870 (53%): **done** 2026-11-19,
    CHANGELOG.md L16247.
  - `tropopause_find` (`findwithbackup` 4 sites, `any_notfound`, `twmo`),
    ~155: **done** 2026-11-19, CHANGELOG.md L16478. Was: a kernel per
    method/fallback, each followed by an `any()` reduction to the host. One column kernel trying the primary method then the
    fallbacks per column (columns are independent).
  - `hack_convect_shallow`, ~95 (21 sites): **done** 2026-11-19,
    CHANGELOG.md L16478. Was: the level loop (`kloop`) runs on
    the host with ~4 kernels per level. One column kernel with levels `seq`
    (columns are independent within a level; the DEBUG `update self` + write
    inside the loop moves out or stays host-only).
  - **Done** 2026-11-19 (value checks through the first radiation call
    only), CHANGELOG.md L16478. RTE input validation (`mo_rte_util_array_validation`
    `any_vals_outside_2d/3d`, `any_vals_less_than_2d/3d`), ~95, each with a
    host reduction: nothing calls `rte_config_checks`, so `check_values` /
    `check_extents` default on. Turn them off from an init phase (namelist
    switch, or on only in DEBUG builds); output bit-for-bit (only the checks
    go).
  - **Deferred** (user, 2026-11-19: est. ~130 launches/step, ~0.1 s/day;
    decide per scheme from the next nsys trace). Many small pointwise
    kernels / `!$acc kernels` array statements in one
    scheme: `compute_cloud_fraction` ~47 (15 sites),
    `hb_diff_exchange_coefficients` (16 sites), `rrtmgp_sw/lw_gas_optics_pre`,
    `rrtmgp_inputs`, ZM, the state updaters (`apply_*`, `qneg`,
    `geopotential_temp`); `gravity_wave_drag_prepare_profiles`' zero-fills
    (4 kernels) could be 1. Merge adjacent loops over the same columns.
  - Not in scope: fusing kernels across schemes (the state-update block that
    follows every process) -- a combined scheme upstream or an xdsl-ccpp
    fusion pass; `async` queues (hide latency, do not reduce launches).
  Estimate: tropopause + hack + RTE checks take ~780 -> ~430 launches/step
  (after the qsat change); merging within schemes plausibly ~300. Test:
  replays CPU+GPU per scheme, GPU subset regression vs the CPU baseline,
  nsys perf run for the counts.
  Update 2026-11-28 (perf29, the "next nsys trace"; after
  `resident-physics-state`): the GPU schemes spend 89% of their CPU time in
  the OpenACC/CUDA runtime (3.23 of 3.61 s/day, rank 0) against 1.37 s of
  kernels. Rank 0, run phase, per day: 27,051 compute constructs (~560/step),
  25,000 scheme data regions (`create` of per-call temporaries: 51,515
  present-table inserts, 99 device allocations), 57,681 waits (host 2.59 s:
  every construct blocks until its kernel ends). Host time 2.60 s compute
  constructs + 1.34 s scheme data regions (27 us each) + 1.15 s caps (419 us,
  the transfers of `gpu-dycore-boundary-residency`); overhead over kernel time
  3.8 s profiled, ~1.9 s clean (perf28 physics 3.31 s mean). Top files by
  constructs/day: compute_cloud_fraction 1,764 (12 sites),
  physics_tendency_updaters 1,519, mo_rte_util_array 1,307, zm_convr 1,225
  (25 sites), tropopause_find 1,182, mo_gas_concentrations 848,
  diffusion_solver 833. Script: `/glade/work/dennis/cam_sima_perf/perf29_launch_overhead.py`.
  Scope widens with this: the waits, not the launches, are now most of the
  host time, so `async` (one queue per scheme call, one `wait` at its end)
  is in scope; and per-call `create` regions of temporaries. compute_cloud_fraction's
  per-point `cldfrc_ice` branch is unblocked (`wv-sat-goffgratch-point-matches-vector`
  done 2026-11-28).
  Design: `CAM-SIMA.xdsl-ccpp/gpu_launch_overhead_design.md`.
  Prototype 2026-11-29: lever 1 (`async` + waits only before host reads and
  `end data`) in zm_convr and compute_cloud_fraction (atmospheric_physics
  `xdsl-support`, uncommitted); xdsl149gpu (GPU subset vs
  20261128-8ee4afa-nvhpc) 9/9 bit-for-bit; perf30 (nsys) for the per-scheme
  waits and host time vs perf29 (a clean physics timer would not resolve a
  ~0.15 s/day ceiling). Next (user, 2026-11-29): roll async out in the order
  below first.
  Deferred idea (user, 2026-11-29, not now): zm_convr's five host round-trips
  kept on the device -- `khighest`/`klowest` (cldprp) and `kmin`/`kmax`
  (closure) reductions dropped for per-column loop bounds (`jb(i)-1 -> lel(i)`,
  `jb(i)-2 -> lel(i)-1`, `lel(i) -> mx(i)-1`; the bodies already guard exactly
  those ranges, and per-column bounds avoid out-of-range `k+1` indexing);
  `ktm`/`kbm` (q1q2_pjr) a device-side global min tested in the next kernel;
  `lengath` a device count, gathered kernels over `ncol` with `i <= lengath`;
  `nfail` checked at the end. Integer-only changes: bit-for-bit by
  construction. Also compute_cloud_fraction kernel fusion (12 constructs ->
  ~4).
  Rollout order for lever 1 (async) + fusion after perf30 confirms the
  prototype (user, 2026-11-29; perf29 profiled host s/day, kernel in brackets):
  1. RRTMGP interface schemes (atmospheric_physics, not the RTE-RRTMGP
     library): rrtmgp_inputs 0.13 (0.01), sw+lw mcica_subcol_gen 0.20 (0.21),
     sw+lw gas_optics_pre 0.12 (0.06), rrtmgp_pre 0.05, rrtmgp_sw_cloud_optics 0.03;
  2. gravity_wave_drag_orographic 0.20 (0.08);
  3. prognostic_cloud_water 0.15 (0.06), cloud_particle_sedimentation 0.10
     (0.03) -- finishes the RK stratiform group with compute_cloud_fraction;
  4. tropopause_find 0.17 (0.08);
  5. update_dry_static_energy 0.11 (0.001), check_energy_chng 0.10 (0.03);
  6. vertical diffusion (diffuse_tracers 0.09 (0.05), diffuse_dry_static_energy 0.04);
  7. diagnostics schemes as a batch (0.26 group, kernel 0.04).
  Overhead-only schemes (kernel << host: rrtmgp_inputs, update_dry_static_energy,
  convert_dry_constituent_tendencies, set_general_conv_fluxes_to_deep, most
  diagnostics) gain most from async + persistent temporaries or one fused
  kernel; kernel-heavy ones (ZM, GWD, tropopause, cloud water, mcica) also from
  host/kernel overlap. ~1.8 s/day profiled in scope. Not here: qneg /
  geopotential_temp (0.53 / 0.41, mostly boundary copies,
  `gpu-dycore-boundary-residency`), RTE-RRTMGP library (upstream on hold).
  Each step: scheme replays CPU+GPU, GPU subset regression vs the CPU baseline.
  Progress: step 1 done 2026-11-29 (6 RRTMGP interface schemes; replays pass,
  xdsl150gpu 8/8; rrtmgp_pre has no run-phase constructs). Step 2 + 4 in
  review: gravity_wave_drag_orographic (4 constructs/call; the `kbot_src` max
  reduction stays synchronous, so 2 waits per call instead of 4) and
  tropopause_find (its 6 fused kernels per call queued through a new optional
  `queued` argument of the public `tropopause_findWithBackup`, which otherwise
  still waits before returning; 1 wait per call instead of 6). Skipped as
  single-kernel, kernel-bound schemes (one kernel per call, host time ~ kernel
  time in perf30; a queue overlaps nothing): prognostic_cloud_water,
  cloud_particle_sedimentation, check_energy_chng. update_dry_static_energy:
  one kernel, no temporaries; its cost is real transfers from the dycore's
  direct call (MPAS dyn_coupling_impl.F90:612, SE dp_coupling.F90:856; ~6
  transfers/step, 0.09 GB/day perf29), like qneg/geopotential_temp:
  `gpu-dycore-boundary-residency`, not lever 2.
  Steps 2 + 4 committed (16dee31, the public tropopause_findWithBackup
  unchanged: a private find_with_backup takes `queued`). User 2026-11-29:
  batches may be checked by replays only, a GPU regression every 2-3 batches.
  Step 6 (vertical diffusion) in review: async in the multi-kernel schemes
  vertical_diffusion_tendencies, hb_pbl_independent_coefficients,
  hb_diff_exchange_coefficients, hb_diff_prepare_vertical_diffusion_inputs;
  the single-kernel ones (solver diffuse_* runs, interstitials) unchanged.
  Left synchronous: the `pure` vertical_diffusion_interpolate_to_interfaces
  (7 kernels), wind_damping_rate and diffuse_horizontal_momentum_timestep_init
  (2 each) -- async/wait in a pure procedure untested with nvfortran;
  dropping `pure` would be a scheme-interface decision (user).
  Step 6 replays pass (hb_vdiff CPU+GPU). Convection/RK batch in review:
  zm_conv_evap (3 kernels), zm_conv_momtran (8; ktm/kbm min stays sync),
  zm_conv_convtran (1 + one kernel per transported constituent; ktm/kbm sync),
  hack_convect_shallow (11; its debug_verbose serial/update self blocks wait
  first), rk_stratiform check_qtlcwat / cloud_fraction_perturbation /
  prognostic_cloud_water_tendencies (2-4 each). After it: full GPU regression
  (third batch since xdsl150gpu).
  Convection batch replays pass (hack_shallow after recapture c19c: c07b
  predated the wv-sat change); xdsl151gpu (full GPU) running. Batch A
  (RRTMGP remainder) in review: rrtmgp_constituents (1 + 1 per gas),
  sw/lw_calculate_fluxes (5/3), sw/lw_aerosols (3/2), rrtmgp_post (2),
  rrtmgp_lw_cloud_optics (up to 5; waits before the snow/graupel helpers'
  synchronous reductions), prescribe_radiative_gas_vertical_profiles
  timestep_init (1 per gas, one wait after the loop).
  Batch A replays pass (rrtmgp CPU+GPU). Batch B in review: 14 small
  multi-kernel schemes (2-7 kernels): gravity_wave_drag_prepare_profiles,
  set_surface_coupling_vars (wait before calc_sea_level_pressure, a
  synchronous helper reading the kernels' results), convect_shallow_sum_to_deep,
  bulk_aerosol_optics, convective_cloud_water, sw/lw_calculate_heating_rate,
  rrtmgp_dry_static_energy_tendency, the set_*_conv_fluxes_* and
  *_prepare_flux_for_check_energy interstitials (no data region: one wait
  before returning). Batch B replays pass (cam4 after recapture c19d: c03f
  predated the HB changes of 2026-11-06/11-20).
  Batch C (diagnostics) with history_output: perf29 put 0.21 of the
  diagnostics' 0.26 s/day in the OpenACC runtime -- their kernels plus the
  synchronous history accumulate kernels. history_output (`xdsl-support`,
  hist_buffer.F90): the 15 device accumulate kernels go async and each device
  accumulate waits once at its end (the caller's queued kernels included:
  history_out_field stays synchronous for every caller -- aerosol_mmr_host,
  prescribed chemistry, MMM/TEMPO diagnostics pass device data too; only
  hist_buffer.o is compiled -acc, so the wait cannot live in cam_history);
  waits before the fill-check reductions, sync_host, device_release. 12
  diagnostics schemes async (waits before reductions and the helpers
  rad_aer_diag_out, scatter_daylit, vertical_diffusion_diagnostic_profiles,
  difference_at_level). Check: GPU regression only (history and restart
  files; no replays).
  For the CAM5/CAM7 GPU ports (user, 2026-11-29; no cam4 effect -- no cam4
  GPU scheme calls a vector qsat since 2026-11-19): with
  `wv-sat-goffgratch-point-matches-vector` done, per-point and vector
  saturation are bit-for-bit, so (1) per-level vector loops become one kernel
  calling the per-point form, as in cam4: compute_cloud_fraction `cldfrc_ice`,
  compute_cloud_fraction_two_moment, eddy_diff (UW), nucleate_ice,
  modal_aero_newnuc, modal_aero_wateruptake; (2) each `wv_saturation` vector
  routine (`qsat_vect`, `qsat_2D`, `qsat_water_vect`, ...; today a data region
  plus 2-5 kernels) becomes one kernel over the per-point routines -- covers
  every remaining caller incl. PUMAS (6 whole-array calls). Verify with the
  callers' replays, CPU and GPU.
  Lever 2 (persistent temporaries) dropped 2026-11-29: perf30 data regions that
  only create/delete temporaries cost 0.14 s/day in all (13.5 us each, 99 real
  device allocations a day); regions with real transfers 1.80 s/day -- the
  dycore boundary (`gpu-dycore-boundary-residency`). Design doc updated.
  **Deferred (user, 2026-11-29): kernel fusion (lever 3) and the ranks-per-GPU
  experiment below wait until the CAM5/CAM7 physics is on the GPU.** Plan:
  finish the async rollout (batches A RRTMGP remainder, B small utilities, C
  diagnostics with a GPU regression), one perf pair (clean + nsys) vs
  perf28/perf29, then pivot to the CAM5 PRs. Why: cam4 physics is ~4% of the
  GPU node's run time (MPAS dycore on the CPU cores 92%); the largest physics
  item left (1.8 s/day of data-region transfers) is the dycore boundary; new
  CAM5/CAM7 schemes change the kernel mix both studies depend on. New ports
  use per-scheme async from the start. The post-rollout nsys trace is the
  starting point when fusion comes back.
  After the lever-1 rollout (user, 2026-11-29): **ranks per GPU experiment** --
  GPU perf case (MPAS 120 km) at 6 (today), 4 and 2 ranks per A100, physics
  time and whole model. Fewer ranks: more columns per kernel and fewer launches
  per GPU, but less overlap between ranks, and the host work that is left on
  fewer cores: inside physics only the OpenACC runtime itself plus a small
  residue (perf29 rank 0: history/PIO, shared library and other ~0.25 of
  5.06 s/day -- every cam4 scheme's compute is on the GPU); outside it the cap
  boundary transfers and the MPAS dycore on the node's CPU cores. Not worth running before the rollout: the result
  moves with the remaining host time per step. Settings only, no code.
- `gpu-port-gw-orographic` — **GPU port of the gravity wave drag schemes.**
  Added 2026-11-05. **cam4 part done 2026-11-19** (`prepare_profiles`,
  `orographic`, shared `gw_drag_prof_column` / `gw_diffusion` column routines,
  `pint` interfaces): CHANGELOG.md L16284. Left (cam7, later per the user's
  plan): `gravity_wave_drag_convection` (deep), `_frontogenesis`, `_ridge`
  (+ `_ridge_beta`), `_moving_mountain` (~4,800 lines) as column kernels
  calling `gw_drag_prof_column` (its optional-argument paths are already
  replay-checked through the host wrapper); their helpers (`calc_taucd`,
  `momentum_flux`, `momentum_fixer`, `energy_fixer`, `adjust_inertial`, ...)
  per column; then they take `pint`, and `gravity_wave_drag_pressure_coordinates`
  and the GW `Coords1D` go. Before that: recapture gw_cam7 (its
  `test_gravity_wave_drag_prepare_profiles` driver is stale since the `pint`
  change). Test: capture_gw_cam7 replays CPU+GPU, gw_cam7 GPU FPHYStest vs the
  CPU baseline (`outfrq_gw_cam7_derecho_gpu`), CPU gw_cam7.
- `host-scheme-present-coherence` — **Resolved (2026-11-25)** -- CHANGELOG.md L17126.
- `radiation-column-blocking` — **Run RRTMGP in column blocks so its
  temporaries scale with the block, not with the rank's columns.** Added
  2026-11-25 (user; GPU memory). RRTMGP's temporaries (vendored RTE work
  arrays and the interface's optics/sources objects) are g-point arrays of
  columns x layers x g-points; perf26 rank 0: ~1.6 GB of OpenACC pool growth
  from RRTMGP at ~1,707 columns (pool growth, not a footprint). Each rank's
  pool keeps its high-water mark, so a GPU holds ranks-per-GPU of them (today
  6 x ~1.6 GB, inferred). The user expects fewer ranks per GPU (maybe 1):
  without blocking the per-GPU total stays the same; with blocks of ~1,900
  columns it drops to about one block's worth (~1/6 of today's RRTMGP share,
  inferred; check against perf27 `nsys_mem`). Occupancy: the main kernels run
  over columns x g-points (1,900 x 112 ~ 210k threads, ~one A100).
  - Where: (a) a block loop in the RRTMGP interface around the SW and LW
    calculations (per-block `nday` compaction), or (b) xdsl-ccpp: a generated
    package-level column loop (caps already slice to `col_start:col_end`;
    package caps slice suite-owned arrays, `chunked-column-slicing`, resolved;
    related `package-cap-runtime-loop-count`) -- reusable for other heavy
    packages. Design decides.
  - Catch: host launch overhead dominates today (perf26: 2.92 s/day in the
    OpenACC/CUDA runtime vs 1.33 s/day of kernels). One rank issuing six blocks
    serializes what six ranks issue in parallel, so pair with async queues
    before testing fewer ranks per GPU.
  - Order: after perf27 shows the per-GPU peak; after the smaller
    `rrtmgp-sw-lw-object-lifetimes`.
- `gwd-orographic-kernel-stack` — **The orographic gravity wave drag kernel
  sets each rank's GPU stack reservation at 1,316 MiB.** Added 2026-11-25
  (user; GPU memory). perf27 (`nsys_mem`, rank 0, CUPTI `localMemoryTotal`):
  the CUDA driver reserves per-thread kernel stack (local) memory for the
  kernel that needs the most and keeps it for the context. Largest:
  `gravity_wave_drag_orographic_run` L358 (the `parallel loop` calling
  `gw_common.F90` `gw_drag_prof_column`) 1,316 MiB; next `check_energy_chng`
  kernels ~760 MiB, vertical diffusion 310-380 MiB. At 6 ranks per GPU that is
  ~7.7 GB of each A100's ~22 GB peak; bringing it to ~760 MiB frees ~3.3 GB per
  GPU. `gw_drag_prof_column`'s own locals are scalars, so the demand comes
  from its callees (automatic arrays) or spills -- not yet identified. Then the
  next kernel sets the reservation, so check_energy_chng follows. Report:
  `/glade/work/dennis/cam_sima_perf/perf27.md`.
  Findings (2026-11-25, `cuobjdump -res-usage` on the perf27 `cesm.exe` and objects;
  read-only):
  - Per-thread stack frame (bytes) of the largest kernels: gravity wave drag
    orographic L358 **5,664** (255 registers, the maximum); `check_energy_chng`
    `timestep_init` L125 3,024 and `run` L311 2,768 (254 registers); vertical
    diffusion horizontal momentum 1,232, tracers 944, dse 896. Frame x max
    resident threads (~221k on an A100) ~1.25 GB matches the 1,316 MiB nsys
    reservation.
  - The device routines in the call chain have no local arrays and report
    STACK 0 themselves (`gw_drag_prof_column`, `gw_ediff_column`,
    `gw_diff_tend_column[_3d]`, `fin_vol_decomp_column`,
    `fin_vol_left_div_column`): the frame belongs to the kernel.
  - Likely cause (inferred, not confirmed by compiler output): array
    descriptors. The kernel calls `gw_drag_prof_column` per column with 38
    arrays to assumed-shape dummies; nvfortran builds a descriptor per array
    argument in the caller's frame, per thread (5,664 / 38 ~ 150 bytes each).
    `check_energy_chng`'s kernels call `hydrostatic_energy_column` with ~25
    array dummies (2.8-3.0 KB): same pattern.
  - Confirm first: one GPU build with `-gpu=ptxinfo` for
    `gravity_wave_drag_orographic.F90` and `gw_common.F90` (stack frame and
    spill bytes per kernel), or a trial of option 3 below and `cuobjdump` on
    the new executable.
  - Fix options: (1) explicit-shape dummies (address only, no descriptor) --
    risky: the scheme's arrays are assumed-shape cap sections, so the compiler
    may create copies (stale device copy, `reference_explicit_shape_dummy_gpu`);
    (2) inline the column routine into the kernel -- safe, but
    `gw_drag_prof_column` is shared by all gravity wave schemes (cam7 ridge,
    convection, frontogenesis); (3) split the call into smaller kernels
    (drag profile, then diffusion), each passing fewer arrays -- the
    reservation follows the largest kernel.
  - Saving (inferred): gravity wave drag alone ~3.3 GB per GPU (to the
    check_energy level); with check_energy too, down to the vertical diffusion
    level (~0.3 GB per rank), ~6 GB per GPU of the ~22 GB peak.
- `rrtmgp-sw-lw-object-lifetimes` — **Free the SW RRTMGP objects before the
  LW calculation; allocate the LW objects after the SW one.** Added 2026-11-25
  (user; GPU memory, see `suite-data-footprint-report`). In `suite_cam4.xml`
  (L272-326) `rrtmgp_inputs` creates `atm_optics_sw`, `aer_sw`,
  `atm_optics_lw`, `aer_lw`, `sources_lw`; `rrtmgp_sw_mcica_subcol_gen`
  creates `cloud_sw`, `rrtmgp_lw_cloud_optics` creates `cloud_lw`; the last SW
  use is `rrtmgp_sw_rte` (SW subcycle), and `rrtmgp_post` only frees
  everything at the end (`rrtmgp_post.F90` L93-127). So all SW objects are
  live during the LW solve, and the LW optics/sources during the SW solve.
  Sizes per rank (MPAS 120 km GPU, ~1,707 columns, 27 radiation layers,
  g112/g128; calculated, two LW sizes checked against perf26 pool growth):
  SW ~265 MB x (nday/ncol), LW ~200 MB. Change (atmospheric_physics interface
  code, no vendored code): a new `rrtmgp_sw_post` right after the SW subcycle
  frees the SW optics and flux objects; LW allocation moves from
  `rrtmgp_inputs` to a new `rrtmgp_lw_inputs` before `rrtmgp_lw_cloud_optics`;
  both outside the diagnostic subcycles (they reuse the objects). Every suite
  with RRTMGP (cam4, rrtmgp test suite, cam7) and the Python composite RRTMGP
  package. Expected (inferred): peak lower by ~150-265 MB per rank
  (~0.9-1.6 GB per A100) if radiation sets the peak -- check with perf27
  (`nsys_mem`) first; bit-for-bit (only lifetimes move). Related, larger:
  column chunking of RRTMGP (every g-point array scales with columns per call).
- `resident-physics-state` — **Resolved (closed 2026-11-28)** -- groups A, B, D, E, minor items 1-4 done; C, F and tracer interpolation moved to `gpu-dycore-boundary-residency`; perf28/perf29 results CHANGELOG.md L17597.
- `gpu-dycore-boundary-residency` — **Keep the dycore state and the constituents on
  the GPU once the dycore runs there.** Added 2026-11-28 (deferred parts of
  `resident-physics-state`, user decisions 2026-11-24/25/28). Groups C (dycore
  and derived state: `u`, `v`, `T`, pressures, `omega`, `phis`, `exner`,
  `zi`, ...), F (`lc_constituent_array`) and `tracer-data-device-interpolation`
  (plan `CAM-SIMA.xdsl-ccpp/tracer_data_device_plan.md`). perf29 (rank 0):
  constituents 2.13 GB/day (4 copies each way per step, one around each group
  call; 0.63 s/day host time), dycore + derived state 0.68, the dycore's direct
  `qneg`/`geopotential_temp`/`update_dry_static_energy` calls 1.0 GB/day.
  Design is in `resident_physics_state_plan.md` (host declares the array
  resident, no constituent step syncs). Pitfalls: those direct calls read a
  present device copy (the 2026-11-12 cam4 SE/MPAS NaNs); the
  constituent array has host aliases (aerosol state objects, MUSICA first-step
  init, default values in `phys_comp.F90`). Not done meanwhile: within-step
  constituent residency (~0.4-0.5 s/day, would be removed again; user
  2026-11-28).
- `capgen-free-build` — **xdsl_ccpp CAM-SIMA builds use no part of
  ccpp_framework.** Added 2026-11-25. User: xdsl_ccpp must be "a complete drop
  in replacement for the existing capgen ... no lingering capgen
  dependencies". Found when CAM-SIMA's `gen_registry` (ccpp_framework's
  `parse_metadata_file`) rejected `memory_space` in hand-written host `.meta`
  (`physics_grid.meta` etc.), blocking `resident-physics-state` item 4 (host
  statics `lat_deg`, `thermodynamic_active_species_{liq,ice}_idx`,
  `tropp_p_loc`). Remaining ccpp_framework uses in an xdsl_ccpp build:
  - `src/data/generate_registry_data.py`: done (steps B and A, 2026-11-28);
    only the capgen metadata reader imports ccpp_framework, on first use.
  - `cime_config/cam_autogen.py`: scheme discovery and the datatable report
    done (steps C, D, 2026-11-28: `py_api.metadata_table_names`,
    `py_api.datatable_report`) and its ccpp_framework imports capgen-only
    (step F) and no longer passes `--framework-src-dir` (step E: the framework
    Fortran sources are xdsl_ccpp's bundled copies only). Left: remove the
    deprecated `ccpp_dsl --framework-src-dir` after a release.
  - Generic helpers: done (step A, CHANGELOG `capgen-free-build` step A,
    2026-11-28).
  - Guard: done (step F, 2026-11-28; CAM-SIMA `test_capgen_free_guard.py`).
  Verify: CAM-SIMA Python tests; old-vs-new identity of every generated file
  (registry, init/restart writers, namelist readers, caps) on all distinct case
  configurations; gnu + nvhpc CPU and nvhpc GPU regressions.
- `gpu-history-accumulate` — **Accumulate history fields on the GPU.**
  Added 2026-11-08. **A full design project (user, 2026-11-10), not
  GPU-optimization work:** the history buffers' redesign needs its own
  design document before implementation. It replaces the dropped
  `gpu-diagnostics-conditional-sync` (per-field pulls in the diagnostics
  schemes put data movement into scheme source -- the cap's job -- and
  every new diagnostics scheme would need them). Goal: diagnostics schemes
  stay unchanged, `history_out_field` accumulates on the device when its
  input is device data (decided at run time), and the cap stops pulling
  the diagnostics schemes' arguments. Notes so far:
  `history_out_field` (`src/history/cam_history.F90:636-782`)
  needs host data every step: `history_out_field` (`src/history/cam_history.F90:636-782`) still
  needs host data every step: per file it looks the name up
  (`find_in_field_list`) and calls `hist_field_accumulate`, which adds the
  values into the file's buffer (avg/var: add; min/max: compare; lst: copy)
  in `buff_1d_accum`/`buff_2d_accum` (`src/history/buffers/src/hist_buffer.F90`,
  ESMCI/history_output submodule `history01_02`). The ~30 cam4
  `_diagnostics` schemes call it every step and do almost no arithmetic
  themselves (unit scaling, gathered-to-column scatter, 0/1 flags), so the
  per-step cost on the GPU is the device-to-host copy plus a CPU
  accumulate. `history_out_field` has no time argument: output frequency
  and averaging live in `hist_configs` and are applied at
  `history_write_files`/`history_wrap_up`.
  Wanted: the accumulation buffers device-resident (allocated with `enter
  data` when the field is added), `buff_*_accum` as device kernels when the
  input is present (`if_present`/`present()` path, host path kept for CPU
  callers and host-only fields), and one `update self` of the buffer at
  write/normalization time instead of one copy of the field per step. The
  name lookup stays on the host (string hash); only the accumulate moves.
  Details to settle: `flag_xyfill` masking, `cols_or_block` indexing, the
  var accumulator, per-file buffers when a field is on several files, and
  instantaneous fields (only the written step matters; with device
  buffers they cost one kernel per step and no copy). Upstream: ESMCI/
  history_output and CAM-SIMA `cam_history`. Test: Kessler and cam4 GPU
  FPHYStest bit-for-bit against the nvhpc CPU baseline (avg normalization
  order must match), plus history_output's own unit tests on CPU.
  Todo (2026-11-12): **history output of derived-type data the scheme
  keeps on the device -- PUMAS's process rates.** Since
  `pumas-proc-rates-residency` (user's option (b)), a GPU build keeps
  `proc_rates` (`proc_rates_type`, 119 arrays) on the device for the
  `micro_pumas_ccpp_run` call only and never copies it back; the host
  copies are unset. Nothing outputs them today (`pumas_diagnostics_run` is
  a placeholder in no suite). The design has to cover them: the cap never
  moves derived-type data (`gpu-ddt-deep-copy-residency`), so the copy
  cannot be the cap's. Costs to weigh: averaged (`'A'`) fields need every
  step's values (accumulated every step), instantaneous ones only on
  written steps, inactive fields none -- usually a handful of the 119 or
  none; copying all ~80 that `micro_pumas_tend` writes every call was
  option (1), rejected. A per-field `update self(...) if(active)` in
  `pumas_diagnostics` is the pattern dropped with
  `gpu-diagnostics-conditional-sync`. Device-resident buffers would let
  `history_out_field` accumulate the components on the device directly,
  but then the device copies must live until the diagnostics run (delete
  in `micro_pumas_ccpp_timestep_final`, not right after
  `micro_pumas_tend`). Until then a tripwire stops a GPU run that outputs
  them: PUMAS `micro_pumas_diags` `proc_rates_on_host` (a parameter,
  `.false.` under `_OPENACC`) and a check at the top of
  `pumas_diagnostics_run` (atmospheric_physics) that returns
  `errflg = 1` while it is false.
  Notes (2026-11-19, user discussion on GPU memory): **only time-averaged
  buffers on the device; instantaneous fields copied at output steps.**
  - Memory: perf20 rank 0 (MPAS 120 km cam4, ~1,700 columns) uses ~1.9 GB
    of device pool memory, mostly RRTMGP work arrays (`mo_rte_solver_kernels`
    806 MB, `rrtmgp_inputs` 247 MB, gas optics 164 MB, SW McICA 154 MB);
    six ranks ~11-12 GB of a 40 GB A100. A CAM4-like monthly h0 (assumed
    50-70 3-D + 80-100 2-D fields, not counted; the CAM-SIMA F1850_C4 /
    F2000_C4 tests have `hist_num_avg_fields = 0`) is ~12-16 KB per column:
    ~65-175 MB per GPU for ne30pg3 / ne120pg3 / MPAS 120 km layouts, about
    x2 with extra tapes or 2x levels; CAM6/7-like lists ~1-2 GB. Confirm
    with the real field list (ESCOMP CAM cam4 `add_default`s or a CAM4 h0
    file) and a measured high-water mark (`nvidia-smi` sampling or nsys GPU
    memory tracking).
  - The layout already separates them: one buffer object per (field, file)
    (`field_info%buffers`), each with its own accumulation type (`lst`,
    `avg`, `min`, `max`, `var`) and its own `data` allocation, so an
    instantaneous and an averaged buffer of the same field can live in
    different memory without a layout change.
  - What blocks it: (1) accumulation is host-only -- polymorphic
    type-bound `buff_*_accum` (select on type, per-column fill checks,
    sample counts, message logger); (2) the field arrives as a host array
    (`field_values(:,:)`), hence the cap's pulls; (3) `lst` buffers are
    overwritten on every `history_out_field` call, not only on output steps:
    nothing at accumulation time asks whether this step writes the file
    (decided later in `history_write_files`; the config has
    `output_freq_separate`).
  - Design direction: `avg`/`min`/`max`/`var` buffers (and `var_buffer`,
    `num_samples`) created on the device at buffer init, accumulated by
    kernels in plain-array routines called with `this%data` (not
    component access in device code: `reference_nvfortran_ddt_component_present_bug`),
    cleared by a kernel after each write, one `update self` per buffer at
    output; dispatch, fill-value logic, sample bookkeeping and logging stay
    on the host (fill checks as a device count + host message). `lst`
    buffers stay on the host and are filled only on output steps, via an
    "is this an output step for this file" query that must agree exactly
    with `history_write_files` (frequency units, `hist_write_nstep0`,
    restart/initial files); on other steps an instantaneous field costs
    nothing (also a CPU saving today). A device-data entry point (or a
    presence check) so diagnostics schemes pass resident arrays and the
    cap stops pulling them.
  - Risks: output-step query drift (an instantaneous field written from a
    stale step -- caught by bit-for-bit history files: CPU baselines,
    multitape and history testmods); `sampled_on_subcycle` fields, several
    `history_out_field` calls per step, blocked (dynamics-grid) buffers.
  Estimate (2026-11-20, user asked; L, ~12-17 engineer-days plus upstream
  review in ESMCI/history_output and CAM-SIMA):
  - history_output `hist_buffer`: avg/min/max/var buffers created on the
    device, plain-array accumulate kernels, clear after write, one
    `update self` per buffer at output, fill checks as a device count with
    the message on the host: 3-4 days.
  - CAM-SIMA `cam_history`: device-data entry point in `history_out_field`
    (or a presence check), `flag_xyfill`, column/block indexing, per-file
    buffers: 2 days.
  - `lst` buffers filled only on output steps (the output-step query must
    agree exactly with `history_write_files`: `hist_write_nstep0`,
    restart/initial files): 2-3 days, the riskiest piece.
  - **Diagnostics schemes on the device: 3-5 days -- a gap in the design
    notes above.** "Diagnostics schemes stay unchanged" does not stop the
    cap's pulls: they come from the schemes being host schemes (no
    `!$acc`, so their arguments are classified host), not from
    `history_out_field`. Pass-through schemes (argument straight into
    `history_out_field`) need `memory_space = device` in `.meta` (or a
    generator rule for history pass-throughs); schemes that compute first
    (unit scaling, gathered-to-column scatter, 0/1 flags) need small ports.
    cam4 has ~30 diagnostics schemes, most a few lines each.
  - Testing: bit-for-bit history files (avg normalization order),
    multitape/history testmods, CPU path unchanged, history_output unit
    tests: 2-3 days.
  - PUMAS `proc_rates` output (todo above): not included, +1-2 days.
  Staging, each its own regression: (1) device avg buffers + device entry
  point (~5-6 days); (2) diagnostics schemes marked/ported to the device --
  where the ~2.1 s/day of diagnostics pulls (perf22 nsys rank 0: 2.63 s
  host time, 6.8 GB/day) goes away (~3-5 days); (3) `lst` on output steps
  only (~2-3 days + testing).
  **Before starting: merge upstream ESCOMP/CAM-SIMA `development`**
  (checked 2026-11-20 via the GitHub API). Local `xdsl-ccpp-adapter` lacks
  b8b67c7 "Restart writing in CAM-SIMA (#514)" (sima0_25_001, 2026-11-09):
  `cam_hist_file.F90` +1379/-493, new `cam_hist_restart.F90`,
  `cam_history.F90`/`cam_history_support.F90` changes; the estimate above
  assumed the pre-#514 files. Expect a conflict with the local 02ac990
  (history01_05 + zero-fill of unsampled columns, upstream issue #571).
  Also missing: f30629d (sima0_25_002, MPAS 8.4.2 -- full CPU+GPU
  regression, check the `MPAS_DYCORE_GPU_OFFLOAD` Makefile switch), ce8331c,
  8d34b02. history_output: local `history01_05` is ahead of upstream's
  `history01_04`. **New requirement from #514:** history restart files
  save mid-window buffers (running averages), so device-resident buffers
  need an `update self` before a restart write and an `update device`
  after a restart read; add to stage 1 (~+1 day).
  **Re-planned 2026-11-23 (user; after the upstream merge):** every buffer type,
  `lst` included, lives on the device in OpenACC builds (one residency rule; an
  instantaneous buffer is the size of its field, ~250 MB per A100 for ~100 3-D
  fields at MPAS 120 km), so the "`lst` filled only on output steps" stage and its
  output-step query are dropped (left as an optional optimization). The host sees
  buffer data only right before an I/O call (`update self` per buffer before
  `write_field` / `write_restart_fields`). Pass-through diagnostics schemes get
  explicit `.meta` `memory_space = device` marks, not an automatic call-tree
  analysis: `history_out_field` accepts host or device data, so analysis could only
  conclude "either" (generator alternative: `device-capable-host-routines`).
  Design document: CAM-SIMA.xdsl-ccpp `gpu_history_accumulate_design.md`.
  Update 2026-11-24 (backlog review): stage 1 (history_output device buffers)
  and stage 2 (diagnostics ports and `.meta` marks) done and verified (CHANGELOG.md L16939)
  (xdsl128gpu-xdsl131gpu, cam4 GPU subset bit-for-bit), not yet committed.
  Left: the RRTMGP diagnostics (after `rrtmgp-flux-object-residency`), commits,
  a full `aux_sima_gpu` regression, CHANGELOG, upstream PRs; PUMAS `proc_rates`
  optional.
  Update 2026-11-24: the RRTMGP diagnostics are done
  (`rrtmgp-flux-object-residency`, CHANGELOG.md L16997): the cam4 cap pulls
  nothing for any `*_diagnostics` call (xdsl132gpu).
- `device-capable-host-routines` — **Classify dummies passed only to
  device-capable host routines as device-capable.** Added 2026-11-23 (user, from
  `gpu-history-accumulate` stage 2). Pass-through diagnostics schemes have no
  `!$acc`, so `fparser2_to_meta.py` (entry-point directive classification)
  classifies their arguments host and the cap pulls them every step; stage 2 marks
  13 schemes `memory_space = device` in `.meta` by hand instead. Generator
  alternative: the host supplies a neutral list of routines that accept host or
  device data (CAM-SIMA: `history_out_field`), like `capture_compile_flags.txt` --
  no host names in xdsl-ccpp; a dummy passed unmodified only to listed routines
  becomes `device_capable`, and rule (a) (`derive_memory_space.py`) makes it device
  where another argument of the same standard name is device. Covers new
  pass-through schemes automatically and would replace the hand marks. Check: unit
  tests for the classifier, cap_oracle diff on every diagnostics scheme (same
  result as the hand marks).
  Example of the noise the hand marks cause (2026-12-03, QP_MPASCP generation):
  `validate_source.py` warns 22 times "sima_state_diagnostics_run: '<arg>' has
  memory_space = device in .meta, but the entry point's OpenACC never uses it on
  the device" (dse, inv_exner, lnpint, ...). `sima_state_diagnostics.meta` marks
  23 arguments device (e887261); only const_array/pdel appear in its `!$acc`
  (TMQ loop), the rest go straight to `history_out_field`. The marks are correct
  and the warnings expected -- not a merge regression (atmos_phys0_34_003 left the
  port and the .meta unchanged). With `history_out_field` listed as device-capable
  these arguments count as used on the device and the warnings go away; the other
  hand-marked diagnostics schemes produce the same warnings.
- **ID: `gpu-port-vertical-diffusion-simple`. Resolved (2026-11-18)** -- CHANGELOG.md L16047.
- **ID: `gpu-port-vertical-diffusion-solver`. Resolved (2026-11-18)** -- CHANGELOG.md L16096.
- **ID: `gpu-port-rk-stratiform`. Resolved (2026-11-18)** -- CHANGELOG.md L16159.
- `cloud-sedimentation-cfint2-error-column` — **Which column the
  `cfint2` "interval was not found" error names (and the same question for
  `prognostic_cloud_water`'s errors).** Added 2026-11-18 (user
  accepted the change, asked to keep it revisitable). The GPU port of
  `cloud_particle_sedimentation` (`gpu-port-rk-stratiform` Stage 2) runs
  `getflx`/`cfint2` per column in one kernel and reports the failure on the
  host after the kernel (max-reduced failing column, liquid before ice). The
  message now names the last failing column over all levels; the original
  named the last failing column at the first failing level (and returned
  there). The original also went on to interpolate with interval 0 (reading
  `x(i,0)`); the port skips it. Results in the error case are not used
  (errflg is set either way). Revisit if anyone relies on the old column
  number: record the first failing level per column and choose on the host.
  `prognostic_cloud_water` (Stage 3) reports the same error as the original
  (first by level, iteration, phase, column, with the original message
  values), but the other columns finish instead of stopping with the
  failing one, so outputs in the error case differ (not used: errflg set).
- `host-caller-device-callee-audit` — **Host schemes that call GPU-ported
  schemes directly.** Added 2026-11-18 (xdsl101gpu: uw_vdiff_gpu BASELINE
  DIFF, UW fields off by O(1) after `gpu-port-vertical-diffusion-solver`
  Stage 2). A host scheme that calls a ported scheme's `_run` itself (not
  through the cap) may pass arrays that are device data in a GPU build; the
  ported scheme's present-or-copy clauses then use the device copy, which is
  stale if the caller changed the array on the host, and its results stay on
  the device while the caller keeps reading the host copy. The cap cannot
  sync calls it does not make, and the replays cannot see it (in a replay a
  host scheme's arguments are never device data). Rule: a host caller passes
  ported callees only arrays that are current on the device, or local copies
  (never device data, so the callee really copies them in and out).
  Fixed in `bretherton_park_diff` 2026-11-18: local copies of kvm, kvh, cgh,
  cgs and tauresx/y (copied back after the momentum call). Gone
  2026-11-18: `rk_stratiform_cloud_fraction_perturbation` ->
  `compute_cloud_fraction_run` (the caller is ported; the call runs inside
  its data region, `gpu-port-rk-stratiform`). Still to read:
  `clubb.F90` -> `hb_pbl_dependent_coefficients_run` (cam7/CLUBB, no test),
  `driver_kessler.F90` -> `kessler_run`/`kessler_update_*` (test driver), and
  any new direct caller when a callee is ported (grep `call .*_run` in
  schemes/).
  Update 2026-11-24 (backlog review): also read `bretherton_park_diff.F90`
  L417/432/443, which call three callees ported 2026-11-06
  (`implicit_surface_stress_add_drag_coefficient_run`,
  `turbulent_mountain_stress_add_drag_coefficient_run`,
  `vertical_diffusion_wind_damping_rate_run`; outputs are host locals, probably
  safe). `clubb.F90` -> `hb_pbl_dependent_coefficients_run` is latent:
  `schemes/clubb` has no `.meta` and cam7 uses `clubb_stub`.
- `gpu-port-bretherton-park` — **GPU port of `bretherton_park_diff` (UW
  PBL).** Added 2026-11-18. `bretherton_park_diff.F90` (724 lines: an
  `nturb` iteration that alternates `caleddy` with direct calls to the
  vertical diffusion schemes) and `eddy_diff.F90` (3386 lines: `caleddy`
  ~1650 with `goto`s and `choice_SRCL` character comparisons, `trbintd`,
  `exacol`, `zisocl` ~850, `compute_radf`, `sfdiag`). Removes the
  host-side copies added for `host-caller-device-callee-audit` and the
  cap syncs around the scheme. Replay: capture_uw_vdiff c13a
  `test_bretherton_park_diff` (run_1, run_2), CALLEE-GPU today. Used by
  cam5 and the uw_vdiff test only, not cam4: low priority until cam5 has a
  test or perf case.
  Re-sized 2026-11-20 (user asked for the size), ~8-12 days. Used only by
  `suite_cam5.xml` and the test suite `suite_vdiff_bretherton_park.xml`
  (`outfrq_uw_vdiff_derecho` testmod); not cam4 or cam7 (CLUBB). Size:
  ~4,200 lines in `schemes/bretherton_park/`: `bretherton_park_diff.F90`
  (746, driver), `eddy_diff.F90` (3,386; `caleddy` alone ~1,400),
  `eddy_diffusivity_adjustment_above_pbl.F90` (90); no OpenACC today.
  Structure of `bretherton_park_diff_run`: an `iturb` loop (`nturb = 5`)
  that calls `trbintd` (turbulence inputs) and `caleddy` (eddy
  diffusivities: convective-layer identification `exacol`/`zisocl`,
  `compute_radf`, `sfdiag`, Galperin stability functions; per-column
  branching and integer layer bookkeeping), then the vertical diffusion
  solver's `diffuse_horizontal_momentum`, `diffuse_dry_static_energy` and
  `diffuse_tracers` (already ported) directly, then `qsat` per point.
  Port: `caleddy` and helpers one thread per column (`!$acc routine seq`
  helpers, levels in order), its large `(ncol, pver)` / `(ncol, ncvmax)`
  automatic arrays restructured into per-column work arrays (the bulk,
  like `gpu-port-zm-convr`); `trbintd` and the driver loops as pointwise or
  column kernels; `qsat` through the device `wv_saturation` routines.
  Today the CPU driver passes host arrays to the ported solver routines
  (host caller of device callees, `reference_host_caller_device_callee`):
  correct, but the callees copy their data in and out on every call, 5x per
  step; a ported driver makes those calls device-to-device, which is most
  of the data-movement gain. Bit-for-bit care: the iteration loop and the
  convective-layer branching; `!$acc loop seq` on inner reductions
  (`feedback_acc_loop_seq_reductions`). Test: `capture_uw_vdiff` replays
  CPU+GPU, then the uw_vdiff GPU subset vs the CPU baseline. Priority:
  after the cam4 data-movement items and `gpu-history-accumulate`, unless
  CAM5 on the GPU becomes a near-term goal.
- **ID: `gpu-port-tropopause-find`. Resolved (2026-11-10, recorded 2026-11-18)** -- CHANGELOG.md L16015.
- **ID: `cap-avoidable-syncs-ported-schemes`. Resolved (confirmed 2026-11-24)** -- `zm_conv_evap` per-point `qsat` (CHANGELOG.md L16247), `landfrac` by rule A (L16629); the cam4 cap is down to 22 `update` lines. The remaining `compute_cloud_fraction` `t` sync is in `gpu-cam4-host-uses-in-device-schemes`; callee-aware classification overlaps `residency-call-args-to-device-callees`.
- **ID: `cap-pulls-unwritten-device-data`. Resolved (2026-11-21)** -- as `gpu-cam4-host-scheme-syncs`, CHANGELOG.md L16750.
- `tropopause-find-untested-algorithms` — **Three `tropopause_find`
  algorithms have no test data and stay CPU-only.** Added 2026-11-10 (user
  request, during `gpu-port-tropopause-find`). `tropopause_find_run` uses
  only `twmo`, `climate`, `cpp`, `hybridstobie` and `findChemTrop`, so the
  capture replays (`capture_rk_stratiform`, `capture_rrtmgp`
  `test_tropopause_find`) exercise only those. `tropopause_analytic`,
  `tropopause_stobie` and `tropopause_wmo` are reachable only through the
  public `tropopause_findWithBackup` (kept for CAM, which picks the
  algorithm itself), are not covered by any capture, and were left as host
  code in the port (comment in `tropopause_findUsing`). Risk: a GPU-built
  caller selecting one of them while its data are device-resident would
  read stale host copies. Revisit: get test data for them (a capture of a
  host that selects them, or a pFUnit test of `tropopause_findWithBackup`
  with each algorithm), then port them the same way and check CPU and GPU
  bit-for-bit. Also untested: the `hybridstobie` path without the
  `hstobie_*` outputs and every path with `tropP/T/Z` absent (the run
  always passes them).
- `gpu-diagnostics-conditional-sync` — **Dropped (2026-11-10)** -- per-field pulls in the diagnostics schemes put data movement into scheme source; reverted, superseded by the `gpu-history-accumulate` design project. CHANGELOG.md L14749.
- **ID: `gpu-port-shared-utility-schemes`. Resolved (confirmed 2026-11-24)** -- all ported and in `GPU_SCHEME_OBJS` (✅ in CAM-SIMA `GPU_SCHEME_STATUS.md`); `initialize_constituents`' run phase takes only errmsg/errcode and needs no port.
- `rrtmgp-dry-static-energy-intent-out` — **atmospheric_physics:
  `rrtmgp_dry_static_energy_tendency` leaves its `intent(out)` outputs
  unassigned.** Found 2026-11-05 replaying c02i: `qrs_prime`/`qrl_prime`
  are `intent(out)` but set only when `calc_sw_heat`/`calc_lw_heat`
  (`= .not. dosw/dolw`, from `rrtmgp_pre`) are true, i.e. on
  non-radiation steps. On radiation steps the model relies on the host
  arrays keeping their previous values, which is undefined for
  `intent(out)`; the replay (`test_rrtmgp_dry_static_energy_tendency`,
  `qrl_prime` max diff 0.42) shows it. On the GPU it would be wrong for
  real: the intent-aware cap (`gpu-sync-intent-aware`) does not copy
  `intent(out)` data to the device before the call, so a ported scheme
  would return stale device values. Fix: `intent(inout)` for both in
  `schemes/rrtmgp/utils/rrtmgp_dry_static_energy_tendency.{F90,meta}`
  (bit-for-bit); upstream PR to ESCOMP/atmospheric_physics. Check
  `calculate_net_heating` and the other rrtmgp utilities for the same
  pattern (done 2026-11-05: `calculate_net_heating` is fine; the other
  findings are `rrtmgp-intent-out-unassigned`). Status 2026-11-05: change
  made in the submodule (uncommitted); the c03a recapture replays
  `test_rrtmgp_dry_static_energy_tendency` cleanly (CPU). Still to do:
  bit-for-bit rrtmgp `/cam-sima-test` (CPU + GPU pair), commit, upstream
  PR.
  Update 2026-11-24 (backlog review): committed in the atmospheric_physics fork
  (a2d10e3, `xdsl-support`); upstream ESCOMP `main` still has `intent(out)`.
  Only the upstream PR is left.
- `rrtmgp-intent-out-unassigned` — **atmospheric_physics: other RRTMGP
  schemes leave `intent(out)` arguments unassigned.** Audit of
  `schemes/rrtmgp/*.F90` and `utils/calculate_net_heating.F90`
  (2026-11-05, while fixing `rrtmgp-dry-static-energy-intent-out`; all
  are `intent = out` in the `.meta`). "Rad-step" = skipped when
  `dosw`/`dolw` is false.
  - Partial extent: `rrtmgp_sw_calculate_heating_rate_run` sets
    `hrate_clrsky` only for `k = ktopcam..pver` and never zeroes it (the
    LW scheme zeroes both arrays first).
  - Early return before any assignment (rad-step):
    `rrtmgp_sw_solar_var_run` `sfac` (`.not. dosw .or. nday == 0`);
    `rrtmgp_sw_gas_optics_run` `toa_src_sw`; `rrtmgp_inputs_run` all 19
    outputs (`.not. dosw .and. .not. dolw`), and its SW/LW derived types
    are initialized only inside `if (dosw .and. nday > 0)` / `if (dolw)`;
    `rrtmgp_lw_cloud_optics_run` all 5 outputs; `rrtmgp_sw_cloud_optics_run`
    all 12 outputs; `rrtmgp_sw_mcica_subcol_gen_run` `cloud_sw` (only
    inside `if (nday > 0 .and. dosw)`).
  - Conditional (config): `rrtmgp_lw_rte_run` `lw_Ds` (only with
    `doLWclrsky`/`use_lw_optimal_angles`); `rrtmgp_lw_cloud_optics_run`
    `snow_lw_abs`/`grau_lw_abs` (only with `do_snow`/`do_graupel`, no
    else); `rrtmgp_inputs_setup_init` `nextsw_cday` (not on the first
    restart step).
  - errmsg/errflg left unset: `rrtmgp_sw_cloud_optics_run` (never
    initialized; on the `dosw` path `errflg` is read at L148 after
    `get_liquid_optics_sw`, which sets it only when some `lamc > 0`),
    `rrtmgp_sw_mcica_subcol_gen_run` (only on error branches),
    `rrtmgp_sw_solar_var_setup_init` (only with `do_spectral_scaling`);
    helper `gam_liquid_lw` returns early without setting them, feeding
    `rrtmgp_lw_cloud_optics_run`'s check.
  - Minor: `rrtmgp_constituents_register` `rrtmgp_dyn_consts` entries
    after the first blank `rad_climate` name are never instantiated.
  Why it matters: an `intent(out)` value is undefined on entry, so code
  relying on the previous value is wrong by the standard; on the GPU the
  intent-aware cap does not copy `intent(out)` data to the device
  (`gpu-sync-intent-aware`), so a ported scheme would return stale
  device data; a capture replay of such an argument compares undefined
  values (and an `intent(out)` derived type's allocatable components are
  deallocated on entry). Fix per case: `intent(inout)` where later
  schemes rely on the kept value (rad-step outputs that persist), or
  assign a value on every path; initialize errmsg/errflg at the top.
  Decide case by case with the scheme owners (upstream PR to
  ESCOMP/atmospheric_physics); check each change is bit-for-bit.
  Found 2026-11-21: `intent(inout)` does not work for outputs whose first
  use in the suite is the scheme itself (all of `rrtmgp_inputs_run`'s and
  both cloud optics' outputs): nothing earlier writes them, so the
  generator no longer makes them suite-owned arrays and the cap passes
  undeclared names (`suite-cap-first-use-inout`). Plan: set them once in
  each scheme's init phase (`intent(out)`), `intent(inout)` in the run
  phase. Meanwhile `rrtmgp_inputs`, `rrtmgp_sw_cloud_optics` and
  `rrtmgp_lw_cloud_optics` are commented out of the `capture_F2000_C4` and
  `capture_cam4` lists (their non-radiation calls fail the replay; the
  rrtmgp capture, radiation every step, still covers them) and their c18a
  drivers sit in `capture_F2000_C4/disabled/`: restore both when this is
  fixed. The errmsg/errflg init of `rrtmgp_sw_cloud_optics_run` and
  `rrtmgp_sw_solar_var_setup_init` is done (committed 2026-11-21);
  `rrtmgp_sw_mcica_subcol_gen_run` already sets them, and `gam_liquid_lw`
  no longer exists.
  Update 2026-11-24 (backlog review): done: errmsg/errflg init in the SW
  routines (28c4f6b), `lw_Ds`, snow/graupel zeroing. Left:
  `rrtmgp_sw_calculate_heating_rate` sets only `hrate` (not `hrate_clrsky`);
  early returns before outputs are set in `rrtmgp_inputs_run`,
  `rrtmgp_sw_solar_var`, cloud optics, mcica, gas optics, and `nextsw_cday`.
  The three c18a drivers are still in `capture_F2000_C4/disabled/`.
- `suite-cap-first-use-inout` — **xdsl-ccpp: an argument first used as
  `inout`, with no host variable and no earlier producer, becomes an
  undeclared name in the cap.** Found 2026-11-21
  (`rrtmgp-intent-out-unassigned`): with `rrtmgp_inputs_run`'s `t_rad`
  etc. declared `intent(inout)`, `cap_oracle` generated a cam4 cap that
  passes `t_rad=t_rad` but declares no `t_rad` -- no error at generation,
  a compile error later. `intent(out)` makes it a suite-owned array
  (persistent across calls); `inout` drops it from that set and host
  matching does not complain. Original capgen rejects such metadata, so
  the fix is a clear generation error naming the argument (or, if wanted,
  treating it as suite-owned). Unit test with a two-scheme suite.
  Update 2026-11-24 (backlog review): latent now: `rrtmgp_inputs.meta` has
  `t_rad` etc. as `intent = out` and the cam4 cap declares `t_rad`. The
  generator gap remains (`suite_variable_model.py` ~L436 makes a variable
  suite-owned only for a first `out`; `host_var_match_pass.py:527` counts
  `inout` as produced).
- **ID: `gpu-port-rrtmgp-wrapper-schemes`. Resolved (confirmed 2026-11-24)** -- every per-step RRTMGP scheme is ported except `solar_irradiance_data`, the diagnostics and the scalar-only `rrtmgp_subcycle`/`rrtmgp_variables`; ✅ in CAM-SIMA `GPU_SCHEME_STATUS.md` for cam4/5/7.
- `gpu-port-aerosol-optics` — **Resolved (2026-11-21)** for bulk aerosols -- CHANGELOG.md L16861, L16903; modal aerosols go with the MAM CCPP-ization.
- **ID: `gpu-port-prescribed-fields`. Resolved (2026-11-19)** -- CHANGELOG.md L16340.
- `gpu-port-rrtmgp-pre` — **Resolved (2026-11-19)** -- CHANGELOG.md L16518.
- **ID: `suite-cap-loop-gpu-sync`. Resolved (2026-11-08)** -- CHANGELOG.md L14633 (`iter_call_guards` walks subcycle loop bodies).
- **ID: `gpu-port-scheme-checklist`. Obsolete (2026-11-24)** -- replaced by CAM-SIMA `GPU_SCHEME_STATUS.md` (`tools/gpu_scheme_status.py`); every row that needed a port is ported.

**ID: `cam-sima-hist-uninit-buffer`. Resolved (2026-11-17)** -- CAM-SIMA 02ac990 (history01_05 + zero-fill unsampled columns); upstream PR #572 merging is outside our control.

**ID: `rte-byband-net-device`. RTE computes the net band fluxes on the
host.** Added 2026-11-16. `net_byband_precalc`
(`rrtmgp/ext/extensions/mo_fluxes_byband.F90`; the same in upstream
`main`, `rte/extensions/`) had no OpenACC/OpenMP directive.
`ty_fluxes_byband%reduce` uses it whenever `bnd_flux_dn` and `bnd_flux_up`
are associated, after `sum_byband` computes those on the device. With the
fluxes object resident on the device, as in the GPU replay drivers and
in a future all-GPU run, `sum_byband`'s `copyout` leaves its results
there. The host subtraction then reads stale host copies, and the
device's `bnd_flux_net` is never set. Found by the first daylit capture
(c10a, `scheme-io-capture-rank-select`): `test_rrtmgp_sw_rte` failed on
GPU on every rank with daylit columns, `flux_allsky%bnd_flux_net` only
(max diff 225 W/m2). The CPU replays and the GPU model runs (fluxes on
the host) were unaffected. Fix: a collapsed device loop with the same
data clauses as `net_byband_full`, applied in the vendored copy
(`schemes/rrtmgp/ext`, detached at v1.9.2; not a test-only edit). The
file is in Depends.nvhpc's OpenACC list, so GPU model builds run it too.
Left: the upstream PR and the submodule update.

Update 2026-11-24 (backlog review): the local fixes are on ext branch
`byband-net-device` (5a1cec9, 971c33e), atmospheric_physics pins 971c33e,
replays and FPHYStest bit-for-bit (CHANGELOG.md L15933). Only the upstream PR
is left (on hold, `project_rte_rrtmgp_upstream_on_hold`).

**ID: `gpu-status-scalar-only-schemes`. Resolved (confirmed 2026-11-24)** -- CAM-SIMA 1e5dbb9 (`scalar_only()`, ➖ mark in `tools/gpu_scheme_status.py`).

**ID: `cap-per-scheme-timers`. Per-scheme timers in the generated caps.**
Added 2026-11-17 (user). Today the CAM-SIMA timing output (ESMF profile /
`cesm_timing`) has only coarse physics timers (`phys_run1`, `phys_run2`;
not even a radiation timer), so per-scheme costs come only from profilers:
`NV_ACC_TIME` (GPU work only, perf13) or `nsys` CPU sampling (rank 0 only,
perturbed, perf14). Neither gives a clean per-scheme comparison between a
4-node CPU run and a GPU-node run. CAM wraps each physics package in
`t_startf`/`t_stopf`; CAM-SIMA already uses `perf_mod` (`t_startf`,
`t_stopf`, e.g. `src/control/cam_comp.F90`).

Proposal: an xdsl-ccpp option (e.g. `--scheme-timers`) that emits a timer
start/stop around every scheme call (and optionally around each group /
subcycle) in the generated suite caps, named after the scheme and phase
(`<scheme>_<phase>`, unique when a scheme is called more than once).
- IR, not text: the calls are ordinary `CallExprOp`s (or a small reusable
  timer op printed by the backend) with string-literal names; no Fortran in
  transforms (CLAUDE.md).
- No host knowledge in xdsl-ccpp: the host names the timer module and the
  start/stop routines (a neutral input, like `capture_compile_flags.txt`,
  or two options); CAM-SIMA's `cam_autogen.py` passes `perf_mod`,
  `t_startf`, `t_stopf` and turns the option on from a case variable.
- GPU: OpenACC regions here are synchronous (no `async`), so a host timer
  around a call measures its kernels and transfers too; the cap's
  `update self/device` syncs sit outside the scheme call and could get
  their own `<scheme>_sync` timers.
- Overhead: two GPTL calls per scheme call (cam4 ~170 calls per step) is
  negligible next to the physics; keep it optional anyway.
- Cap syncs timed separately (part of the base item): the cap's own data
  movement is generated by xdsl-ccpp, so it can be wrapped exactly --
  `<scheme>_sync_in` around the `update device`/`update self` that feed a
  scheme call, `<scheme>_sync_out` around those after it, and
  `<group>_data` around the group-level `enter/exit data` regions. This
  splits perf13's 4.8 s/day of cap syncs per scheme, on every rank.
- Step 2 (optional, ~2-3 days): data movement inside a scheme (e.g.
  RRTMGP's own `copyin`/`copyout`) is invisible to host timers -- a timer
  around the call lumps CPU work, kernels and those transfers together.
  Close the gap with the OpenACC profiling interface (OpenACC 2.6
  `acc_register_library` / `acc_prof_register`, supported by nvhpc): a
  small host library registers callbacks for the upload/download (and
  optionally compute) events and accumulates transfer time and bytes under
  a "current scheme" name, which the cap sets just before each scheme call
  (an extra generated call next to the timer start, again as IR with the
  host naming the routine). Report per scheme: total time, cap-sync time
  and bytes, in-scheme transfer time and bytes, kernel time -- the
  perf13 + perf14 breakdown in every run's normal output, all ranks, no
  profiler. Library lives on the host side (CAM-SIMA, beside `perf_mod`);
  overhead one callback per transfer. Test: a GPU perf run whose numbers
  are checked against an `acc_time` (perf13-style) run.
Test: pytest/FileCheck goldens with and without the option; cap_oracle diff
shows no change when off; a CPU and a GPU `/cam-sima-perf` run where the
check tabulates the per-scheme timers (the perf skill would then compare
CPU vs GPU per scheme directly).

**ID: `rrtmgp-gpu-data-movement`. Umbrella: the RRTMGP data movement and
CPU work left after the wrapper ports.** Added 2026-11-17 (user).

State (s72, 2026-11-17): every compute scheme of the RRTMGP chain runs on
the GPU, bit-for-bit (`rrtmgp_inputs` through gas/cloud optics, McICA,
RTE, fluxes, heating rates, `rrtmgp_post`). Left:
- Per-step CPU schemes with cap syncs: none left (`gpu-port-rrtmgp-pre`
  and `gpu-port-prescribed-fields` resolved 2026-11-19).

Update 2026-11-24 (backlog review): phase 2 done; `suite-cap-loop-gpu-sync`
closed (CHANGELOG.md L14633). Left: the broadband part of
`rrtmgp-flux-object-residency` (resolved 2026-11-24, CHANGELOG.md L16997), the 2-D-section part of
`residency-call-args-to-device-callees`, and the optional pinned-memory
experiment.
- `flwds` around `rrtmgp_post` (one host line after its data region).
- The four history-diagnostics schemes (`update self` of what they read;
  stay on the host by decision, `gpu-history-accumulate`).
- No work: `rrtmgp_subcycle`, `rrtmgp_variables` (scalars only),
  `solar_irradiance_data` (1-D spectral data), the constituent stubs (no
  cap syncs).
- Hidden in the schemes: each GPU wrapper copies its RTE object in or out
  itself, so the `ncol x nlay x ngpt` optics and source arrays cross the
  bus several times per radiation call.

Phase 0 -- measured (perf13, 2026-11-17: MPAS 120 km cam4, one GPU node,
24 ranks, `NV_ACC_TIME=1`; rank 0, s per simulated day; physics
`phys_run1+2` = 37.8):
- RRTMGP transfers inside the schemes and RTE: 6.11 (16% of physics);
  RRTMGP GPU kernels: 0.34; the cap's radiation syncs: 0.45. RRTMGP is
  56% of all OpenACC transfer time (11.6).
- Eight sites carry 5.45 of the 6.11, all one pattern: gas optics and
  McICA copy `tau`/`ssa`/`g` and `sources` out at the end of their calls
  (`mo_gas_optics_rrtmgp.F90:751/754`, `rrtmgp_lw_gas_optics.F90:361/396`,
  `rrtmgp_sw/lw_mcica_subcol_gen.F90` region ends), and
  `rrtmgp_lw_rte.F90:60` (1.15) / `rrtmgp_sw_rte.F90:66` (1.02) copy them
  back in. ~58 MB per array per call (estimated from shapes; acc_time has
  no byte counts).
- `kdist` is NOT copied per call (corrects the earlier assumption): the
  tables go to the device once in `init_abs_coeffs`; the per-call cost at
  `rrtmgp_lw_gas_optics.F90:361/396` is the `sources` arrays.
- The phase-1 cap syncs of the original plan are negligible:
  `const_array` 0.076, `rrtmgp_pre` (both phases) ~0.012, `flwds` 0.004.
  The largest radiation-related cap sync is aerosol:
  `update device(aer_tau, aer_tau_w, aer_lw_abs)` + `aer_tau_w_g` 0.19,
  from cam4's host `aerosol_optics` (`gpu-port-aerosol-optics`).
- Tables: scratchpad `perf13_acc_rank0.md` of the 2026-11-17 session
  (parser `perf13_acc_time.py`); no `perf13.md` in the results directory.

Phase 1 -- measured (perf15, 2026-11-17: same case and `NV_ACC_TIME=1`,
after `rrtmgp-rte-object-residency`; report
`/glade/work/dennis/cam_sima_perf/perf15.md`):
- `phys_run1` 32.6 -> 22.3 s/day (-10.3), the drop phase 1 predicted from
  perf14's 10.8 s/day RRTMGP total.
- RRTMGP transfers in scheme/RTE files 6.1 -> ~0.48 (slowest rank),
  kernels ~0.26; the gas-optics, McICA and RTE object copies are gone and
  `rrtmgp_inputs` is 0.016 (zeroing via RTE's `zero_array` on the
  device). Estimated RRTMGP total now ~1 s/day (no nsys rerun).
- What is left of the 0.48 (per routine, not per site):
  - flux objects, still host-resident by design: ~0.17
    (`rrtmgp-flux-object-residency`);
  - RTE input-validation reductions: ~0.15
    (`rrtmgp-rte-validation-transfers`, resolved 2026-11-19);
  - gas concentrations (`set_vmr`/`get_vmr`): ~0.05
    (`rrtmgp-gas-concs-device-vmr`);
  - scheme inputs still coming from the host: ~0.1.
  These are latency-bound (thousands of tiny copies at ~1600 columns
  per rank), not bandwidth-bound. Together ~0.5 s/day, small against the
  ~21 s/day of CPU physics on the GPU node (`zm_convr` 9.1 in perf14).
- Not RRTMGP: `aerosol_optics`' `update device` stays a cap sync
  (~0.14, `gpu-port-aerosol-optics`).

perf14 (`nsys`, same case, rank 0, ~13% profiler slowdown; report
`/glade/work/dennis/cam_sima_perf/perf14.md`, parser `perf14_nsys.py`):
- RRTMGP is the largest group of GPU-node physics: 10.8 s/day (26%);
  `zm_convr` 9.1 (22%) is next.
- `rrtmgp_inputs` costs 4.7 s/day on the host (11% of physics), ~94% of it
  in `rrtmgp_inputs_run` zeroing the newly allocated RTE arrays every
  radiation step (`tau`/`ssa`/`g`, LW `lay/lev_source`, aerosol optics
  arrays) -- which the rte data regions then copy in. Residency (creating
  and zeroing the objects on the device) removes both.
- The ported RRTMGP schemes are transfer-bound (kernels 0.33 s/day):
  `rrtmgp_sw_mcica_subcol_gen` 1.47, `rrtmgp_sw_rte` 1.24,
  `rrtmgp_lw_gas_optics` 1.01, `rrtmgp_lw_rte` 0.86 s/day, nearly all
  blocked on copies.
- Transfers overall: 40.6 GB/day at ~4.9 GB/s effective -- many small
  copies from pageable host memory. RRTMGP's own regions 53% of bytes, cap
  syncs 44%.
- Expected from phase 1: ~10 of RRTMGP's 10.8 s/day (zeroing + copies).

Phases (reordered by the measurement):
0b. Pinned-memory experiment (optional, ~0.5 day): an MPAS GPU perf run with
   nvhpc `-gpu=pinned` (page-locked host allocations) to see how much of
   the remaining transfer time is pageable-memory overhead; cheap, informs
   phase 1 and the cap syncs generally. Check bit-for-bit vs the CPU
   baseline (should be unaffected).
1. Done 2026-11-17 (`rrtmgp-rte-object-residency` resolved; flux objects
   moved to phase 4). Original plan:
   RTE objects resident (5-8 days): first `rte-caller-supplied-orientation`
   and a confirmation of `rte-byband-net-device`, then
   `rrtmgp-rte-object-residency` (device copies created where the objects
   are allocated, deleted in `rrtmgp_post`; `rrtmgp_inputs`' zero fills on
   the device; `flwds` inside `rrtmgp_post`'s region; explicit
   `update self` for the host diagnostics). Decide where the enter/exit
   lives: RTE `alloc_*`/`finalize` (upstream, on hold) or the CCPP
   wrappers (local, suggested for now). Expected: most of the 6.1 s/day
   of copies plus `rrtmgp_inputs`' 4.7 s/day of host zeroing (perf14).
   Then a clean perf run (no acc_time) and an `acc_time` rerun as the
   after.
2. Cap-sync cleanups: done 2026-11-19 (`gpu-port-rrtmgp-pre`,
   CHANGELOG.md L16518; `gpu-port-prescribed-fields`, L16340).
3. Framework (optional, 1-2 weeks): `residency-call-args-to-device-callees`
   (residency from the source, then drop `memory_space = device` from the
   four RRTMGP `.meta` files); check `suite-cap-loop-gpu-sync` against the
   s72 cap (the sw diagnostic subcycle already gets its `update self`
   inside the loop) and close it if it no longer applies.
4. Leftover transfers after phase 1 (optional, low priority, ~0.5 s/day
   together, perf15): `rrtmgp-flux-object-residency`,
   `rrtmgp-gas-concs-device-vmr` (`rrtmgp-rte-validation-transfers`
   resolved 2026-11-19).

Out of scope here: the history diagnostics (`gpu-history-accumulate`),
`gpu-port-aerosol-optics` (cam4/5/7 production; the rrtmgp FPHYStest uses
the zero stub), `gpu-status-scalar-only-schemes` (status-table cosmetics).

Test per phase: rrtmgp replays CPU and GPU, the rrtmgp GPU FPHYStest
against an nvhpc CPU run (zero tolerance), the cam4 GPU regression against
the CPU baseline, and the cap's `update self`/`update device` list.

**ID: `rrtmgp-rte-object-residency`. Resolved (2026-11-17)** -- optics and LW source objects created on the device where allocated (`rrtmgp_inputs`, `rrtmgp_lw_cloud_optics`, `rrtmgp_sw_mcica_subcol_gen`) and deleted in `rrtmgp_post`; replay drivers copy out-objects back; perf15 `phys_run1` 32.6 -> 22.3 s/day. CHANGELOG.md L15884.

**ID: `rrtmgp-flux-object-residency`. Resolved (2026-11-24)** -- CHANGELOG.md L16997. Follow-up (deferred by the user): the parent `%fluxes` descriptor is still copied per RTE call and in `rrtmgp_post`.

**ID: `rrtmgp-rte-validation-transfers`. Resolved (2026-11-19)** -- value checks through the first radiation call only. CHANGELOG.md L16478.

**ID: `rrtmgp-gas-concs-device-vmr`. `set_vmr` copies each gas's mixing
ratio from the host every radiation call.** Added 2026-11-17 (user), from
perf15.

Update 2026-11-24 (backlog review): likely done. The fix asked for is already
in the code (1b7ae07, 2026-11-16): `gas_vmr` is computed in a `create` region
in `rrtmgp_lw/sw_gas_optics_pre` and passed to `set_vmr` while present;
`get_vmr` fills a `create` region in `mo_gas_optics_rrtmgp.F90`. The ~0.05
s/day may be present lookups or `set_vmr_2d` reallocating `conc` when `nday`
changes. Settle with an nsys byte count for `set_vmr`/`get_vmr`; close if no
bytes move.

- `mo_gas_concentrations.F90` `set_vmr_2d` (`!$acc kernels copyin(w)`)
  and `get_vmr_2d`: ~0.05 s/day of transfers in perf15.
- With `w` already present on the device (computed on the device in
  `rrtmgp_lw/sw_gas_optics_pre` and passed while resident), `copyin`
  moves nothing; no RTE change needed.
- Test: gas-optics-pre replays CPU/GPU, rrtmgp GPU FPHYStest.

**ID: `residency-call-args-to-device-callees`. Arrays a scheme hands to a
device-aware callee are classified "host".** Added 2026-11-16 (user).
Partly done 2026-11-20 by rule B of acc-derive-memory-space (CHANGELOG.md L16629): a whole
array or contiguous rank-1 section passed to a CALL or function reference
(type-bound too) inside the scheme's data region that names it is no host
use; `memory_space = device` dropped from `rrtmgp_sw_rte.meta` (4),
`rrtmgp_lw_rte.meta` (2), `toa_src_sw` and `tsfg`. Left: `p_lay`, `p_lev`,
`t_lay` in both gas-optics `.meta` files, passed as 2-D column sections
(`x(iCol:iCol2,:)`, which may need a host temporary in general), so they
keep the explicit device with a comment.

The acc-copy-residency rule (`fparser2_to_meta.py`, `ACC_HOST`) counts any
host-code reference to an array named in a copy clause as a host use --
including an actual argument of a call inside the scheme's own `!$acc data`
region that names it. The cap then syncs that array around the call as if
the scheme read and wrote the host copy. That is right when the callee is
host code (`compute_cloud_fraction_run` and `zm_conv_evap_run` pass
`temp`/`t` and `pmid` to the host vector `qsat`/`qsat_water` inside their
data regions) and wrong when the callee works on the present device copy
(the RRTMGP wrappers handing `p_lay`, `p_lev`, `t_lay`, `tsfg`,
`toa_src_sw`, `coszen_day`, the albedos, `sfc_emiss_byband` and `lw_Ds` to
RTE's `gas_optics`, `rte_sw`/`rte_lw` and `compute_optimal_angles`).

Found 2026-11-16 (c66 rrtmgp GPU vs xdsl91 CPU, `COMPARE_cpu_gpu`
DIFF: all daylit SW fields wrong, LW identical):
- `rrtmgp_sw_solar_var` (ported) made `toa_src_sw` device-resident.
- In `rrtmgp_sw_gas_optics`, RTE then wrote the resident device copy and
  the wrapper's `copyout` copied nothing back, so the host copy stayed
  stale.
- The cap's `update device(toa_src_sw)` after the call overwrote RTE's
  result with that stale host copy.

Interim fix (2026-11-16, user): `memory_space = device` on those arguments
in `rrtmgp_sw_gas_optics.meta`, `rrtmgp_lw_gas_optics.meta`,
`rrtmgp_sw_rte.meta` and `rrtmgp_lw_rte.meta`. An explicit device wins over
the derivation (`derive_memory_space.py`), so the `qsat` callers keep the
safe default. Downside, and why this item exists: the `.meta` files are no
longer backward compatible with capgen-v1, which does not know
`memory_space`.

Wanted: robust, and compatible with a generator that knows nothing of
memory spaces. Options:
- Classify such call arguments by the callee's own residency:
  `apply_callee_residency` exists for routines it can scan. RTE is under
  `rrtmgp/ext`, and its calls are partly type-bound
  (`gas_props%gas_optics(...)`), which need resolving through the objects'
  types.
- An annotation in the Fortran source that capgen-v1 ignores (a comment
  form, cf. the `!$ccpp` source annotations), saying "this callee uses
  the device copy".
- Name the device-aware libraries (e.g. RTE's modules) as such.
Whichever is chosen, run cap_oracle over every case: other schemes may
change residency.

Note (2026-11-16, s67): a blanket "this library is device-aware" claim
would have been wrong for RTE. RRTMGP's gas-optics front end set
`top_at_1` from the host `play(1,1)`/`play(1,nlay)`; with `memory_space =
device` on `p_lay` and `pmid_rad` device-only after the `rrtmgp_inputs`
port, the host copy was stale and rank 1 solved LW upside down. Fixed in
the vendored RTE (`rte-byband-net-device`), but it argues for classifying
from the callee's own code (a scan that sees host element reads such as
`play(1,1)` outside any `!$acc` region) over an annotation or a library
list, which would hide such reads.

**ID: `rte-caller-supplied-orientation`. RTE gas optics infers the vertical
orientation from `play` on every call.** Added 2026-11-16 (user).

`gas_optics_int`/`gas_optics_ext` (`rrtmgp/frontend/mo_gas_optics_rrtmgp.F90`,
still so on upstream `main` d8f1e8c) call
`optical_props%set_top_at_1(play(1,1) < play(1,nlay))` each call. The
orientation is a property of the model grid, fixed for the run, yet it is
recomputed per call -- and was computed on the host, which broke s67 once
`pmid_rad` became device-only (rank 1 solved LW upside down). Interim fix
(2026-11-16, in the vendored ext, branch `byband-net-device`): the
comparison runs in a small `!$acc kernels` region (one launch + 1-byte copy
per call; see `rte-byband-net-device`).

Wanted: state the orientation once.
- RTE: an optional `top_at_1` argument to `gas_optics`, or keep an
  orientation already set on the optical-props object (`set_top_at_1`) and
  infer it from `play` only when the caller set none.
- CCPP side: work it out once at init from the reference pressures
  (`pref`), keep it with the RTE objects (or a module variable of the
  gas-optics wrappers), and pass it on every call; nothing read from
  `play` on host or device.
- Then drop the interim kernel. Goes upstream (earth-system-radiation/
  rte-rrtmgp) together with `net_byband_precalc` when RTE work resumes
  (on hold since 2026-11-16).

Test: rrtmgp replays CPU/GPU; rrtmgp GPU FPHYStest and cam4 GPU tests
identical to the nvhpc CPU runs.

Decision (2026-11-17, user): the interim per-call kernel stays. An
implementation was made and reverted (patches in that session's
scratchpad, not kept): it changed the gas-optics scheme interfaces for
no measurable gain. Not a prerequisite of the residency work; only
worth doing as part of an upstream RTE PR when RTE work resumes.

**ID: `capture-gpu-poison-host-inputs`. Idea (not committed to): GPU replay
drivers overwrite host copies of device-resident inputs.** Added 2026-11-16
(user: "add it as an idea; I want to think a bit more about it").

The GPU replay drivers `enter data copyin` each device-resident input from
the host, so the host copy stays valid and a host read of that input in the
scheme -- or in a library it calls -- goes unnoticed. In the model the host
copy is stale. Twice on 2026-11-16 the replays passed while the full model
failed:
- c66: the stale `toa_src_sw` sync (`residency-call-args-to-device-callees`);
- s67: RRTMGP's gas-optics front end set `top_at_1` from the host
  `play(1,1)`/`play(1,nlay)` after `rrtmgp_inputs` made `pmid_rad`
  device-only; rank 1 solved LW upside down (local ext fix
  `rte-byband-net-device`).

Idea: in the generated driver (`#ifdef USE_GPU` only; never in caps or
schemes), after the `enter data copyin` of a device-resident input, fill
its host copy with NaN (integers: a sentinel); outputs are still copied out
and compared on the host. CPU replays unchanged. A CMake option on the
driver build (e.g. `CCPP_CAPTURE_POISON_HOST`, default ON) to turn it off
when bisecting. A replay that then fails means the scheme reads that input
on the host: its classification (device vs host/synced) is wrong, or the
scheme/library has a host read like `top_at_1`.

Open questions before committing: intent(inout) arguments (copied in and
out; poison only the in side); module-state inputs restored by setup
phases; whether a sentinel for integers/logicals is meaningful.

## Design problems: re-derived information and special-casing (review 2026-10-28)

Found while fixing `advected-constituent-host-binding` and
`rk-top-lev-host-match`, which had one root cause: a decision one pass made
(how the suite cap names, merges and classifies arguments) was not recorded
in the IR, so later passes re-derived it from scheme metadata keyed by local
name, each with its own collision rules, and disagreed with it. Since
`rk-top-lev-host-match`, suite subroutines carry each argument's standard
name and dimension names as `arg_attrs` (`suite_arg_attrs`,
`SUITE_ARG_STD_NAME`/`SUITE_ARG_DIM_NAMES`); the items below move the
remaining consumers onto it and remove the guessing; open items are taken
opportunistically.

- `lifecycle-cap-arg-std-names` — resolved 2026-10-28 (it was
  `ccpp_register`/`ccpp_init`/`ccpp_final`, not the group phases).
  CHANGELOG.md L13011.
- `cap-oracle-check` — resolved 2026-10-28: `xdsl_ccpp/tools/cap_oracle.py`
  (`diff`, `capgen`), usage in DEVELOPERS.md. CHANGELOG.md L12972.
- `cap-oracle-ci` — **Run cap_oracle in CI.** Today it runs on Derecho
  against built cases. In CI it needs the generator inputs (committed
  fixtures of the suites' `.meta`/suite files, or a CAM-SIMA checkout with
  submodules) and, for `capgen`, a ccpp_framework checkout. Start with
  `diff` against the PR's base on a fixed set of suites.
- `cap-oracle-kessler-capgen` — **capgen cannot check Kessler.** capgen
  rejects xdsl-only metadata (`memory_space` in `kessler.meta`), so
  `cap_oracle capgen` reports the Kessler suites as NO CAPGEN. Give capgen
  copies of the `.meta` files with xdsl-only properties removed; they do not
  change what CPU caps should do.
- `gpu-data-arg-std-names` — resolved 2026-10-28. CHANGELOG.md L13038.
- `chost-arg-std-names` — resolved 2026-10-28. CHANGELOG.md L13091.
- `cap-oracle-examples` — resolved 2026-10-28. CHANGELOG.md L13067.
- `arg-flags-not-in-names` — resolved 2026-10-29. CHANGELOG.md L13116.
- `raw-fortran-in-ir` — resolved 2026-10-29. CHANGELOG.md L13162.
- `fortran-decls-as-text` — resolved 2026-10-29. CHANGELOG.md L13210.
- `fortran-exprs-as-text` — resolved 2026-10-29. CHANGELOG.md L13259.
- `cpp-text-in-ir` — resolved 2026-10-29. CHANGELOG.md L13324.
- `active-condition-ir` — resolved 2026-10-30. CHANGELOG.md L13406.
- `gpu-debug-text` — resolved 2026-10-30. CHANGELOG.md L13371.
- `printer-trailing-whitespace` — resolved 2026-10-30. CHANGELOG.md L13406.

To re-measure target-language text in the IR: scan the transformed IR's string properties
(`tests/unit/test_ir_names_are_identifiers.py` does this for the
completed_ir goldens and a C++-host example) and the string literals (not docstrings) of
`xdsl_ccpp/transforms/` for Fortran/C++ syntax (`::`, `intent(`,
`.true.`, `/=`, statement keywords, intrinsic calls, `!$`), excluding the
frontends that parse Fortran input (`fparser2_to_meta`,
`fortran_preprocess`, `validate_source`, `module_dependency_resolver`),
diagnostic messages and single-token metadata keys.
- `suite-cap-mode-flags` — resolved 2026-10-30. CHANGELOG.md L13536.
- `split-large-generators` — **Very large functions** where special cases
  collect: `_generate_constituent_api` (904 lines),
  `_generate_lifecycle_fn` (657), `_generate_ccpp_cap_module` (454),
  `_build_chost_ftn_text` (404), `_generate_cam_lifecycle_wrappers` (354).
  Split by responsibility when touched. Related: comments and docstrings
  often narrate history (review rounds, earlier fix attempts) rather than
  describe the current design; trim them in the same edits.
  Update 2026-11-24 (backlog review): current sizes:
  `_generate_constituent_api` 826, `_generate_lifecycle_fn` 554,
  `_generate_ccpp_cap_module` 445, `_build_chost_ftn_text` 408;
  `_generate_cam_lifecycle_wrappers` was removed (#180). Also large:
  `print_ftn.print_op` 647, `ccpp_dsl.set_parser_arguments` 358,
  `cpp_interop._build_chost_wrapper_body` 337.
- `dead-code-coverage` — resolved 2026-10-30. CHANGELOG.md L13467.
- `active-pointer-association` — **Pass `active`-gated optional
  arguments by pointer association, as capgen-v1 does.** xdsl-ccpp wraps
  the scheme call in one `ActiveCheckOp` per distinct condition and emits a
  copy of the call for each combination, omitting the inactive arguments
  (`suitecap/call_sequence.py` `_build_active_gated_call_ops`): 2**N calls
  for N conditions. capgen-v1 (`capgen/generator/suite_resolver.py`
  transform cases 2 and 4, `group_cap.py`) makes one call: each optional
  argument is passed through a pointer wrapper (types generated in
  `ccpp_<suite>_types.F90`), associated with the host variable (or a
  transform temporary declared `target`) when the condition holds and
  nullified otherwise; a disassociated pointer passed to a non-pointer
  optional dummy is not present. It also guards a non-optional argument
  whose host declares `active`: if the condition is false it sets
  errflg/errmsg and returns. xdsl-ccpp has no such guard. Build it from
  `scf.if`, `PointerAssignOp` and `NullifyPointerOp`; host variables must
  then be `target`s. Changes var_compat, instances and advection output.
- `py-api-docs-current-style` — **The documented Python API is the old
  style.** README's Python API section teaches `@ccpp_scheme`,
  `ccpp_scheme_from_meta` and `emit_ir`; CAM-SIMA's suites-py use
  `ccpp_scheme_ref`, `ccpp_composite`, `ccpp_package`, `forLoop` and
  `export_suite`. `emit_ir` is documented in py_api as the older name for
  `export_suite` but is still used by the README and the in-repo example
  scripts (`examples/{helloworld,advection,ddthost}/..._py.py`, run by the
  `-py` FileCheck goldens). `ccpp_scheme_from_source` and the script-side
  `--scheme-files` loading run only when a suite script is executed
  directly, never through `ccpp_dsl --py` (which merges the `.meta` files
  itself); only `test_py_api_composition.py` calls them. Rewrite the README
  section in the CAM-SIMA style, move the example scripts to
  `export_suite`, deprecate then remove `emit_ir`, and decide whether the
  standalone script path stays supported. Found by `dead-code-coverage`.
- `expr-text-identity-keys` — **`_expr_text` builds Fortran text as an
  identity key.** `transforms/util/cap_shared.py` `_expr_text` renders a
  reference as Fortran (`exner(col_start:col_end, 1:nz)`), and the passes use
  the string to decide whether two references are the same
  (`merge_adjacent_updates`, the section check before a device push,
  `gpu_debug_print_pass` bounds) and whether a value has a definite name.
  Nothing prints it, but it is target syntax in a transform. Replace it with a
  structural key (a tuple of op kind, names, literals and sub-keys) and
  `has_definite_name` (added by `capture-size-bounds`), which decides from the
  ops. Found 2026-11-06.
- `generation-error-last` — **A failed generation ends with a summary
  line, not the cause.** Added 2026-11-07 (xdsl66n, F2000_C7/gw_cam7). When
  the optimizer subprocess fails, it prints its `Error:` (e.g. the host
  variable matching failure), then `ccpp_dsl`'s `finish_pipeline_stage`
  adds `Error: running ccpp optimizer failed (exit code 1)`, and CAM-SIMA's
  `cam_autogen.py` prints all of it (`ERROR: xdsl_ccpp cap generation
  failed:`, warnings first, then the errors, then that summary) before
  CIME's traceback. Read from the end, the output shows only the summary
  and the traceback. Wanted: (1) xdsl-ccpp -- no generic "... failed (exit
  code N)" line when the stage's subprocess already printed an `Error:`
  (keep it when the subprocess died silently: crash, signal); (2)
  CAM-SIMA -- in the CamAutoGenError message, warnings first and the
  `Error:` lines last, directly above CIME's traceback. Unit tests for both.
  (The stray `'` after the summary comes from CIME's exception wrapping.)
- `capgen-api-qmin` — resolved 2026-10-31. CHANGELOG.md L13618.
- `generic-suite-schemes` — resolved 2026-10-31. CHANGELOG.md L13591.
