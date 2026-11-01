# Function-file tools

Helper scripts that turn fit results into constant `.func` files and convert between the old
and current parameter naming. They are run by hand — no Snakefile or other script invokes them.

## Layout

```
tools/func/
├── save_default.py        freeze Pc couplings from a fit result
├── save_default_cp.py     turn a non-CP fit result into CP-format constants
├── convert_func.py        old <-> new parameter naming
├── z_name.txt             Z-resonance name map (reference only, not read by the code)
└── archive/               historical .func files kept for reference
```

`z_name.txt` duplicates the `Z_FWD` table hardcoded in `convert_func.py:20-27`. The scripts do
not read the text file; if the map ever changes, both must be updated (or the script switched
to reading the file).

## The `.func` format

One parameter per line:

```
<name> = <value> +/- <error> [C] L(<min> - <max>)
```

- `C` marks the parameter as **constant**. Its absence means the parameter floats.
- `L(min - max)` is the allowed range. `-INF - +INF` means unbounded. The bounds are part of
  the fit setup, not decoration — a `.func` with the wrong range changes the minimisation.
- `RooArgSet::readFromFile` matches by name; a parameter present in the model but absent from
  the file keeps its compiled-in default. A name in the file that the model does not know is
  silently ignored.

## Scripts

### `save_default.py`

Reads a fit-result `.func`, writes a companion file containing only frozen Pc parameters.

Rules:

1. Keep only lines whose parameter name starts with `Pc` — this covers both the Pc
   resonances and the PcScat scattering terms.
2. Force every kept line to constant: `L(...)` becomes `C L(...)`.
3. The one exception is `overall`: its constant flag is removed, so it stays fitted.
   Fixing the LS shape while letting the overall run is what keeps a term's strength and
   phase free while its structure follows the external input.

```
python3 save_default.py [-i INPUT] [-o OUTPUT]
```

Defaults: `new_result_sample.func` → `new_default_sample.func`, relative to the current
working directory.

### `save_default_cp.py`

The CP analogue. Reads a non-CP fit result and produces a self-contained constant file in the
CP parameter naming.

Rules:

1. Keep only lines whose parameter name starts with `Pc` **and** ends with `_re` or `_im`.
2. Every kept coupling also gets a bk counterpart:
   `Pc4457_Bp_re` → `Pc4457_bk_Bp_re`, `PcScat_S1_L1_im` → `PcScat_S1_bk_L1_im`.
3. Fixing policy — the shape follows the external input, the CP difference is left to the
   bk side:

   | parameter | Lb | bk | why |
   |---|---|---|---|
   | `overall` | floating | floating | strength and phase must stay fitted |
   | `Bp` | const | floating | the Lb-vs-bk difference is physical |
   | `L0, L1, L2` | const | const | strong vertex, CP conserving |

4. The base parameter lines are **not** carried over — the output is self-contained.

```
python3 save_default_cp.py [-i INPUT] [-o OUTPUT]
```

Defaults: `new_result_sample.func` → `new_default_sample_cp.func`, relative to the current
working directory.

### `convert_func.py`

Converts between the legacy parameter naming (the `legacy/RooTDalitz` tool) and the current
framework's naming. Eleven bidirectional rules, hardcoded:

| # | Old | New |
|---|---|---|
| 1 | `a_/p_<comp>_<name>` | `Lz<name>_<comp>_re/im` |
| 2 | `m0_/width_<name>` | `Lz<name>_m0/width` |
| 3 | `m_<old_idx>` | `LzSpline_<new_idx>_mkp` |
| 4 | `SI/SR/SI2/SR2_<old_idx>` | `LzSpline_S1/S3_<new_idx>_im/re` |
| 5 | `a_/p_<Bp\|L0..L2>_<Zname>` | `Pc<pdg>_<comp>_re/im` |
| 6 | `m0/g<d>/rg<d>_<Zname>` | `Pc<pdg>_<same>` |
| 7 | `fsc_ZM<S>SC<idx>` | `PcScat_S<S>_fscat_C<idx>` |
| 8 | `m0/width_S01` | `LzSpline_m0/width` |
| 9 | `I/R_<Zname>` | `Pc<pdg>_overall_im/re` |
| 10 | `a_/p_<Bp\|L0..L3>_Xplus` | `Tccs_<comp>_re/im` |
| 11 | `m0/width_Xplus` | `Tccs_m0/width` |

Spline indices are renumbered by sorted mass (`SPLINE_FWD`); unmatched lines are copied as-is
and listed at the end of the run.

```
python3 convert_func.py old.func new.func            # old -> new
python3 convert_func.py -r new.func old.func         # new -> old
```

Rule 9 covers the **PcScat overall** factors: the legacy format had `I_ZM1SC1` / `R_ZM1SC1`
for the S-wave scattering term, which converts to `PcScat_S1_overall_im` / `_re`. The current
`create_Jpsip_nonresonant` does not create those parameters — see the next section.

## Typical workflow

```
fit  ──►  new_result_sample.func
              │
              ├─ save_default.py     ──► new_default_sample.func      (non-CP, Pc only)
              │
              └─ save_default_cp.py  ──► new_default_sample_cp.func   (CP, Pc + _bk)
                                              │
                                              └─ used as -i <initial func> for the next fit
```

`convert_func.py` is used once when porting an old result into the current framework, not in
the regular loop.

## Who decides what floats

The `.func` file is the single source of truth for which parameters float. Code supplies
values and errors; it should not hard-code a parameter to be fixed.

Pc resonances and PcScat terms go through one function, `randomize_and_fix_Pc_couplings`
(`src/execute/configure_parameters.cpp`). Couplings are reached by **parameter name** — they sit
behind `RooFormulaVar` (shifted L = L × overall), so handling them by list slot would fail.
`overall`, `Bp`, `L0`, `L1` and `L2` are each handled when the parameter exists; existence
decides, not the family name. That is what makes a resonance and a non-resonant scattering term
behave as the same kind of object here.

The one rule not read from the func is a physical constraint: for J = 1/2 the L2 slots are
unreachable — `PartWaveCoffZ`'s parity filter never reads them — so the code fixes them to zero
by name. Everything else follows the func.

The `overall` factor is always floating by design: it carries a term's strength and phase, which
must stay fitted even when the LS shape is pinned by an external input. That is why the func
writers strip the constant flag from `overall` lines rather than freezing them.

## Keeping these scripts in sync with the model code

These scripts hardcode parameter names. Whenever the model's parameter naming or set changes,
the scripts must follow. Known coupling points:

- **PcScat overall** — implemented: `create_Jpsip_nonresonant` builds
  `PcScat_S<S>_overall_re/im` (default (1,0)), so `convert_func.py` rule 9 now maps onto a real
  parameter. `save_default.py` freezes every `Pc*` line, so a saved result pins the overall too;
  leave it unmarked in the func if it should float.
- **PcScat `L0`** — both save scripts treat `PcScat_*_L0` specially: dropped by
  `save_default.py`, kept floating by `save_default_cp.py`. A renaming of that slot breaks both.
- **`_bk` naming** — `make_bk_name()` in `save_default_cp.py` recognises exactly
  `Pc<dddd>_...` and `PcScat_S<d>_...`. Any new prefixed family needs another branch.

## `archive/`

Historical `.func` files, kept because it is not known which of them are still needed. They are
data, not tools; nothing in the repository references them.
