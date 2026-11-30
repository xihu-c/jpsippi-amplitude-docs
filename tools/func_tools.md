# Function-file tools

Helper scripts that turn fit results into constant `.func` files and convert between the old
and current parameter naming. They are run by hand — no Snakefile or other script invokes them.

## Layout

```
tools/func/
├── make_pc_card.py        build the first-step (Pc lineshape) card from an external .func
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

### `make_pc_card.py`

The first-step card generator. It takes an external analysis' `.func` and writes the card a
first-step fit starts from:

```
python tools/func/make_pc_card.py SOURCE.func OUTPUT.func [--dry-run]
```

What it does, and nothing else:

1. keeps `Pc<id>_{m0,g*,rg*}` and `PcScat_S<n>_fscat_C*`;
2. marks every kept line constant, copying value, error and limits verbatim — the written line
differs from the source line only by the inserted `C`;
3. appends `<family>_overall_{re,im} = (1, 0)`, constant, one pair per family it found.

The card therefore has **no free parameter**: it states the Pc lineshape and leaves every degree
of freedom to the couplings elsewhere.

The `overall` pair is added because the external analysis predates that parameter: it exists in
the model, and a card that omits it lets the `RooRealVar` default (floating) through.

The tool refuses to write in three cases: no Pc lines found, a line whose value or limits drifted
from the source, or any output line that would float. Run it with `--dry-run` to print the card
instead of writing it.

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

### Which card goes with which model

Every `new_default_initial*.func` shipped in the model directories is a **Pc-only** card
(0 lines starting with `Lz`). Source of each one:

| model | card in the repo | produced by |
|---|---|---|
| `RCModel` (non-CP) | `Fit_Jpsippi/func/new_default_initial.func` (76 lines) | `save_default.py` |
| `RCModel_cp` | `Fit_cp/func/new_default_initial_cp.func` (116 lines, 44 `_bk` lines) | `save_default_cp.py` |
| `RCModel_cpuni` | `Fit_cpuni/func/new_default_initial.func` — byte-identical to the non-CP card | `save_default.py` |
| `RCModel_cpcor` | `Fit_cpcor/func/new_default_initial.func` (80 lines, 8 `_bk` lines) | **hand-edited, no script** |
| `RCModel_cpextend` | `Fit_extend/func/new_default_initial_extend.func` (104 lines, 32 `_bk` lines) | **hand-edited, no script** |
| `RCModel_cpdelta` | the non-CP card itself, unchanged | `save_default.py` — its δ are derived from the centres, so no `_bk` line and no separate card exists |

### A "Pc only" card is not self-contained

Both save scripts keep only `Pc*` lines. Lookup is by name, so **every parameter absent from the
card keeps its compiled-in default** (`tools/func/README.md`).

Feeding a `save_default*.py` output to `-i` therefore pins the Pc couplings to the external input
and lets every Lz coupling start from its default value.

That is the meaning of "default" in the file names — not a missing conversion step. A merged card
(Lz + Pc values together) is a *fit result*, not an initial card; it has to go through
`save_default.py` / `save_default_cp.py` first.

### cpcor / cpextend cards are hand-made (rule not settled)

Neither script describes these two models. What the repository actually contains:

| | `Fit_cpcor/func/new_default_initial.func` | `Fit_extend/func/new_default_initial_extend.func` |
|---|---|---|
| lines / `_bk` lines | 80 / 8 | 104 / 32 |
| `Pc<id>_Bp` | const | **floating** |
| `Pc<id>_bk_Bp` | const | absent |
| `Pc<id>_L0..L2` | const | const |
| `Pc<id>_bk_L0..L2` | absent | const |
| `PcScat_S*_L0` | absent | absent |
| `Pc<id>_overall` | absent | absent |

The `const` written on `Pc<id>_L0..L2` in both cards describes those two files, not the rule: under
the settled rule those centres float and only their deltas are pinned to zero. The `Bp` difference
between the two cards is the same kind of leftover.

These were edited by hand and no rule has been fixed for them. Until one is, treat any change
to these two cards as a design decision rather than a mechanical update — the "which `_bk`
slots exist", "is `Bp` floating" and "why is `PcScat_*_L0` missing" questions all come from this
gap.

The gap is now closed: the fixed-vs-floating rules are specified in the "Fixed-vs-floating rules
for an initial card" subsection below, and the CP executable owns the delta question. The two
cards in the table above predate that rule and have not been regenerated against it.

## Who decides what floats

The `.func` file is the source of truth for which parameters a fit uses. Code supplies values and
errors, and owns a small set of pins that physics mandates — a slot the amplitude never reads, or
a delta two flavours must share. Those pins are listed below; everything else follows the file.

Pc resonances and PcScat terms go through one function, `randomize_and_fix_Pc_couplings`
(`src/execute/configure_parameters.cpp`). Couplings are reached by **parameter name** — they sit
behind `RooFormulaVar` (shifted L = L × overall), so handling them by list slot would fail.

`overall`, `Bp`, `L0`, `L1` and `L2` are each handled when the parameter exists; existence
decides, not the family name. That is what makes a resonance and a non-resonant scattering term
behave as the same kind of object here.

The one rule not read from the func is a physical constraint: for J = 1/2 the L2 slots are
unreachable — `PartWaveCoffZ`'s parity filter never reads them — so the code fixes them to zero
by name. Everything else follows the func.

The `overall` factor is constructed floating: it carries a term's strength and phase. The save
scripts therefore strip the constant flag from `overall` lines rather than freezing them.

The first-step card is the exception — it pins `overall` at the identity (1, 0), because once the
LS couplings float on their own a floating `overall` only restores the degenerate `L × overall`
product. See the next subsection.

### Fixed-vs-floating rules for an initial card

The `C` flag is the only control surface: a line without `C` floats, a line with `C` is pinned
for the whole fit. Two properties of the mechanism decide what a card has to mark:

1. **A parameter absent from the card keeps its construction state, and that state is not
   uniform.** `RooRealVar(name, title, value)` is **constant**; `RooRealVar(name, title, value,
   min, max)` is **floating**. Omitting a line therefore pins it or frees it depending on how the
   component was built — never assume which.
2. **A value copied from another analysis does not carry its intent with it.** Copying
   `<name> = <value> +/- <err> L(...)` verbatim also copies that analysis' `C` flag. The flag has
   to be decided again for this card; the source's flag describes the source, not this fit.

Rules that follow from the model, and which a Pc card has to honour:

| parameter | flag | why |
|---|---|---|
| `Pc<id>_m0`, `_g*`, `_rg*` | **`C`** | the whole Pc lineshape is an external input, not something this fit is allowed to reshape |
| `PcScat_S*_fscat_C1..C4` | **`C`** | same: the scattering lineshape is an input |
| `Pc<id>_overall` | `C` at (1, 0) on a delta card | see above; `RCModel_cpdelta` also pins it after the card, but honours a card that frees it |
| `<res>_bk_*` (delta, `cp` / `cpcor` / `cpextend`) | **never written by a card** | the CP executable fixes them; see "What the CP executable decides by itself" |
| `<coupling>_delta_<re\|im>` (delta, `cpdelta`) | **never written by a card**, except to pin one weak δ at a chosen value | same rule, same owner; the name is derived from the centre coupling |

The card therefore carries **no free parameter at all**: it is a statement of what the lineshapes
are, and every degree of freedom the fit uses comes from the couplings elsewhere.

`rg` is not an independent knob. For `Pc4312`, `g1 = g4 × rg1` is a `RooFormulaVar`, so pinning
`g4` alone leaves `g1` floating as long as `rg1` floats. "The g is fixed" therefore means pinning
both the base coupling and every ratio that builds a derived one — which is what the card does.

The coupling slots a J = 1/2 member does not carry are pinned to zero by the code, not by the card:
`randomize_and_fix_Lambda_parameters` zeroes and freezes everything past the four complex pairs
such a wave carries (`p3p1`, `m3m1`), so no card can float them.

The Pc family has its own rule
(`fit_to_zero` inside `randomize_and_fix_Pc_parameters`). A delta on a pinned slot is pinned with
it, for the same reason.

### What the CP executable decides by itself

Two pins belong to the model rather than to a card, so no card can enter them wrongly:

| delta | stance | why |
|---|---|---|
| Pc/PcScat `L0..L2`, Tccs `L3` | the **delta** is constant at 0; the central value still floats | strong-decay couplings: both flavours share one central value |
| Lz LS couplings, Pc/PcScat `Bp`, Tccs `Bp + L0..L2` | the **delta** is free from 0; the central value floats as usual | weak production couplings, the only place a CP difference can sit |

"Strong" describes the vertex, not the tunability. The central value of `Pc<id>_L0..L2` is a
fitted parameter in both the base and the CP fit — `Pc4457_L0_re` came out free in each. Only its
delta is pinned to zero, because both flavours must read the same strong vertex.

The strong ones are pinned in the cpextend execute path right after the initial `.func` is read
(`src/execute/execute_cpcor.cpp`), so a card that leaves them floating has no effect. The weak
ones are created at zero by the component builders, so a card that omits them starts at delta = 0.

`RCModel_cpdelta` states the same stance in its own vocabulary.

Its δ are named
`<coupling>_delta_<re|im>`, derived from the centre coupling, and the same execute path pins the
strong ones by that name right after the card is read; the weak ones are created at 0 and
floating, with no bound of their own.

The scale anchor `N1535_p1p1` keeps the anchor convention:
`re` free within ±5, `im` pinned at 0, while its centre is 1, i.e. the 1+0i basis. A card that
sets that centre to anything else is refused, so the basis can never change silently.

At this basis the fit drives several N* couplings to O(10–60) and Pc/Tccs to O(100–300): the anchor
pins one coupling, not the chain's scale, so read the couplings with that in mind.

Three gates come with that model. A card carrying `_bk_` lines is refused instead of read —
`RooArgSet::readFromFile` skips names the model does not have, so a CP card written for
`cpextend` would be dropped whole and still return a "successful" NLL.

A `_delta_` name the model
does not have is refused for the same reason.

A card still carrying the old `Lz<id>_` names of the
N\* family is refused too: that family is now `N<id>_` (matching the reference implementation), and
the whole family would otherwise be skipped while the fit converged with it at its defaults —
`tools/migrate_lz_to_n.py` rewrites such a card.

Consequence: **a base (non-CP) fit result is a valid CP input as it stands.** No conversion step
and no `_bk_` lines are needed.

Feeding the base card straight to `RCModel_cpextend` starts the CP fit at delta = 0 and reproduces
the base NLL. Measured on the run3 base fit: the CP start came out at −26373.00465011 against the
base's −26373.00471406.

A `_bk_` line in a card is needed for exactly one purpose: pinning one individual weak delta to a
value other than "free at 0".

What a floating Pc pole coupling costs was measured on the run23 base fit: with `Pc4457_g2` free
it settled on its lower limit (−9.99994 of a ±10 range), the lineshape sharpened, and `L0` grew to
|710| to compensate.

The resonance's fit fraction went from 0.44 % to 54 % in that fit. The same card with `g` pinned
leaves the pole coupling at its input value.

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
