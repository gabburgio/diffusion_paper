"""Reference and Fick's-law currents per unit lethargy versus energy.

For each energy group g the Fick current  J_g = sum_h D_gh * (-dphi_h/dx)  is built
with three diffusion coefficients and compared with the reference net current
tallied by Serpent on the surface x = 4 cm:

    os   out-scatter (infinite-medium) D_g = 1/(3 Sigma_tr,g)   [INF_DIFFCOEF]
    mg   multigroup P1 matrix D = (1/3) (Sigma_t - Sigma_s1^T)^-1  [from INF_TOT, INF_SP1]
    cmm  cumulative migration method D_g                         [CMM_DIFFCOEF]

All coefficients come from the infinite-medium CMM run; the flux gradient is a
central finite difference between two gcu cells of width h placed on either
side of the current surface.

Group currents are divided by the group lethargy width
du_g = ln(E_{g-1} / E_g), so that the area under the curve on a log-energy axis
is proportional to the current. The legend gives the integral error
||J^Fick - J^ref||_1 / ||J^ref||_1 of each Fick current.

Usage
    python plot_currents.py                 # 69g_watt, 0.1 cm cells (default)
    python plot_currents.py --width 0.7     # same case, 0.7 cm cells
    python plot_currents.py --ylinear       # linear current axis (lin-log plot)
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import serpentTools as srp
from matplotlib.ticker import LogLocator, NullFormatter, ScalarFormatter

REPO = Path(__file__).resolve().parent

# Cases. `pairs` maps cell width h (cm) -> (inner, outer) gcu universes that
# straddle the current surface; `legend_loc` puts the legend in an empty corner
# of the log-log plot and `legend_loc_linear` (a loc, or (loc, bbox_to_anchor);
# default "upper left") in one of the lin-log plot;
# optional `skip_bottom_groups` drops that many lowest-energy groups from the
# plot and the integral errors.
CASES = {
    "69g_watt": dict(
        n_groups=69,
        res=REPO / "69g/69g_watt/69g_res.m",
        det=REPO / "69g/69g_watt/69g_det0.m",
        cmm=REPO / "69g/cmm_69g_watt/cmm_res.m",
        out_dir=REPO / "69g/69g_watt",
        pairs={
            0.01: ("det_cu1", "det_cu2"),
            0.1: ("det_cu3", "det_cu4"),
            0.7: ("det_cu5", "det_cu6"),
        },
        default_width=0.1,
        legend_loc="lower right",
        legend_loc_linear=("upper center", (0.58, 1.0)),   # between the two peaks
    ),
    # Same Watt source, current surface 0.5 cm from the vacuum boundary.
    "69g_watt_highgrad": dict(
        n_groups=69,
        res=REPO / "69g/69g_watt_highgrad/69g_res.m",
        det=REPO / "69g/69g_watt_highgrad/69g_det0.m",
        cmm=REPO / "69g/cmm_69g_watt/cmm_res.m",
        out_dir=REPO / "69g/69g_watt_highgrad",
        pairs={
            0.1: ("det_cu3", "det_cu4"),
            0.5: ("det_cu5", "det_cu6"),
        },
        default_width=0.1,
        legend_loc="lower right",
        legend_loc_linear=("upper center", (0.58, 1.0)),   # between the two peaks
    ),
    # 175-group (VITAMIN-J) structure. Its res.m (126 MB) exceeds GitHub's file
    # limit and is not in the repository: keep it at `res` or pass --res.
    "175g_watt": dict(
        n_groups=175,
        res=REPO / "175g/175g_watt/175g_res.m",
        det=REPO / "175g/175g_watt/175g_det0.m",
        cmm=REPO / "175g/cmm_175g_watt/cmm_res.m",
        out_dir=REPO / "175g/175g_watt",
        pairs={
            0.1: ("det_cu1", "det_cu2"),
            0.5: ("det_cu3", "det_cu4"),
            1.0: ("det_cu5", "det_cu6"),
        },
        # The narrow groups make the 0.1 cm gradient noisy (1 sigma ~5 %, up to
        # >50 % above 5 MeV); 0.5 cm is ~12x quieter and only -1.05 +- 0.12 %
        # off the 0.1 cm one, while 1.0 cm is -12.5 % off.
        default_width=0.5,
        legend_loc="lower left",
    ),
    # 172-group structure, current surface 0.5 cm from the vacuum boundary.
    # Its res.m (122 MB) exceeds GitHub's file limit and is not in the
    # repository: keep it at `res` or pass --res.
    "172g_watt_highgrad": dict(
        n_groups=172,
        res=REPO / "172g/172g_watt_highgrad/172g_res.m",
        det=REPO / "172g/172g_watt_highgrad/172g_det0.m",
        cmm=REPO / "172g/cmm_172g_watt/cmm_res.m",
        out_dir=REPO / "172g/172g_watt_highgrad",
        pairs={
            0.01: ("det_cu1", "det_cu2"),
            0.1: ("det_cu3", "det_cu4"),
            0.5: ("det_cu5", "det_cu6"),
        },
        # 0.01 cm is too noisy (median 1 sigma 24 %); 0.5 cm, whose outer cell
        # runs up to the vacuum boundary, is 10-13 % high above 10 keV. 0.1 cm
        # agrees with 0.01 cm within noise (-0.2 +- 1.8 % below 1 MeV). Its
        # gradient is negative in the top two groups (14.9-19.6 MeV, 1 sigma
        # 350-750 %), which carry 0.006 % of the current; the log axis cannot
        # show the negative Fick values, so the Fick curves stop at 14.9 MeV
        # there; the lin-log plot draws them (indistinguishable from zero).
        default_width=0.1,
        legend_loc="lower center",
        legend_loc_linear=("upper center", (0.58, 1.0)),   # between the two peaks
    ),
    "70g_20MeV": dict(
        n_groups=70,
        res=REPO / "70g/70g_20MeV/70g_res.m",
        det=REPO / "70g/70g_20MeV/70g_det0.m",
        cmm=REPO / "70g/cmm_70g_20MeV/cmm_res.m",
        out_dir=REPO / "70g/70g_20MeV",
        pairs={1.0: ("det_cu1", "det_cu2")},
        default_width=1.0,
        legend_loc="upper left",
        # The structure stops at 10.7 eV: neutrons leave the bottom group
        # mostly by scattering below it, which Serpent's CMM tally does not
        # count, so CMM_DIFFCOEF there is ~1e-3 of its true value. Left out of
        # the plot and of the integral errors.
        skip_bottom_groups=1,
    ),
}

# Drawing order = legend order. CMM last so it sits on top.
# Colors: CVD-validated categorical trio (orange / aqua / blue); line style is
# a second encoding so the curves stay distinguishable in grayscale print.
REFERENCE = dict(label="Reference (Monte Carlo tally)", color="0.1", ls="-", lw=2.4)
METHODS = {
    "os": dict(label="Fick, out-scatter $D$", short="Out-scatter",
               color="#f47230", ls=(0, (4, 1.5))),
    "mg": dict(label="Fick, multigroup matrix $D$", short="Multigroup matrix",
               color="#00b894", ls=(0, (1, 1))),
    "cmm": dict(label="Fick, CMM $D$", short="CMM", color="#257de0", ls="-"),
}


def p1_matrix_diffcoef(sigma_t, sigma_s1):
    """(1/3) (diag(Sigma_t) - Sigma_s1^T)^-1, i.e. the closed form of the
    Neumann series (1/3) Lambda sum_n (Sigma_s1^T Lambda)^n used in multi.py.

    sigma_s1[g, g'] is the P1 scattering g -> g'.
    """
    return np.linalg.inv(np.diag(sigma_t) - sigma_s1.T) / 3.0


def compute(case, width):
    """Return energy edges, reference current and Fick currents, all in
    ascending energy."""
    G = case["n_groups"]

    # Diffusion coefficients (infinite-medium CMM run). Group order: fast -> thermal.
    univ = srp.read(str(case["cmm"])).getUniv("0", 0, 0)
    edges = np.asarray(univ.groups)                       # G+1, descending
    sigma_t = univ.infExp["infTot"]
    sigma_s1 = univ.infExp["infSp1"].reshape(G, G)        # [from, to]
    D = {
        "os": np.diag(univ.infExp["infDiffcoef"]),
        "mg": p1_matrix_diffcoef(sigma_t, sigma_s1),
        "cmm": np.diag(univ.gc["cmmDiffcoef"]),
    }

    # Finite-difference gradient. infFlx is volume integrated, so
    # (F_in - F_out) / h^2 = -dphi/dx * A, with A the surface area that the
    # current detector also integrates over.
    res = srp.read(str(case["res"]))
    inner, outer = (res.getUniv(name, 0, 0) for name in case["pairs"][width])
    minus_grad = (inner.infExp["infFlx"] - outer.infExp["infFlx"]) / width**2

    # Reference current. Detector bins run thermal -> fast: flip to fast -> thermal.
    det = srp.read(str(case["det"])).detectors["curr"]
    j_ref = -np.flip(np.asarray(det.tallies))

    j_fick = {k: d @ minus_grad for k, d in D.items()}

    # Return everything in ascending energy for plotting with stairs(),
    # dropping excluded bottom groups only now, after the full-structure
    # matrix D has been applied.
    k = case.get("skip_bottom_groups", 0)
    return dict(
        edges=edges[::-1][k:],
        j_ref=j_ref[::-1][k:],
        j_fick={key: v[::-1][k:] for key, v in j_fick.items()},
    )


def _clip_outliers(ax, edges, ref, fick, factor=0.1):
    """Keep the log y-axis on the bulk of the data.

    Positive Fick values below `factor` times the smallest reference value
    (e.g. a near-zero CMM coefficient in a sink group) would stretch the axis
    by decades; put the axis floor below the remaining data instead and label
    each off-scale group with its value.
    """
    floor = factor * ref.min()
    off = {k: np.flatnonzero((v > 0) & (v < floor)) for k, v in fick.items()}
    if not any(idx.size for idx in off.values()):
        return
    in_range = np.concatenate([ref] + [v[v >= floor] for v in fick.values()])
    ax.set_ylim(bottom=in_range.min() / 2.0)
    for key, idx in off.items():
        for g in idx:
            x = np.sqrt(edges[g] * edges[g + 1])
            # Vertical arrow down to the axis floor, from the text's lower-left corner.
            ax.annotate(f"{METHODS[key]['short']}: {fick[key][g]:.2g}\n(off scale)",
                        xy=(x, 0.0), xytext=(x, 0.30),
                        xycoords=("data", "axes fraction"),
                        textcoords=("data", "axes fraction"),
                        ha="left", va="bottom", fontsize=8.5, color="0.2",
                        arrowprops=dict(arrowstyle="->", color="0.2", lw=0.7,
                                        relpos=(0.0, 0.0), shrinkA=0, shrinkB=0))


def plot(data, out_stem, legend_loc="lower right", legend_anchor=None, ylinear=False):
    """Log-energy axis; log current axis, or linear one if `ylinear`. On the
    linear axis equal areas under the curves are equal currents."""
    edges, j_ref = data["edges"], data["j_ref"]
    du = np.log(edges[1:] / edges[:-1])                   # lethargy width per group

    plt.rcParams.update({
        "font.size": 10,
        "axes.labelsize": 10,
        "legend.fontsize": 9,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "mathtext.fontset": "dejavusans",
    })
    fig, ax = plt.subplots(figsize=(7.0, 4.2), layout="constrained")

    ref = j_ref / du
    ax.stairs(ref, edges, baseline=None, color=REFERENCE["color"],
              ls=REFERENCE["ls"], lw=REFERENCE["lw"], label=REFERENCE["label"],
              zorder=2)
    fick = {}
    for key, style in METHODS.items():
        j = data["j_fick"][key]
        fick[key] = j / du
        integral = 100.0 * np.abs(j - j_ref).sum() / np.abs(j_ref).sum()
        # On the log axis NaN leaves a gap where the value cannot be shown.
        shown = fick[key] if ylinear else np.where(fick[key] > 0, fick[key], np.nan)
        ax.stairs(shown, edges,
                  baseline=None, color=style["color"],
                  ls=style["ls"], lw=1.2,
                  label=f"{style['label']}  ({integral:.1f} %)", zorder=3)

    ax.set_xscale("log")
    if not ylinear:
        ax.set_yscale("log")
    for axis in (ax.xaxis,) if ylinear else (ax.xaxis, ax.yaxis):
        axis.set_major_locator(LogLocator(base=10, numticks=20))
        axis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10), numticks=20))
        axis.set_minor_formatter(NullFormatter())
    ax.set_xlim(edges[0], edges[-1])
    if ylinear:
        # Axis from zero (or the lowest negative value) with a x10^n multiplier.
        lowest = min(0.0, *(v.min() for v in fick.values()))
        ax.set_ylim(bottom=1.05 * lowest)
        if lowest < 0:
            ax.axhline(0.0, color="0.6", lw=0.6, zorder=1)
        fmt = ScalarFormatter(useMathText=True)
        fmt.set_powerlimits((0, 0))
        ax.yaxis.set_major_formatter(fmt)
    else:
        _clip_outliers(ax, edges, ref, fick)

    ax.grid(True, which="major", color="0.88", lw=0.5)
    ax.set_axisbelow(True)
    ax.set_xlabel("Energy (MeV)")
    ax.set_ylabel(r"Current per unit lethargy, $J_g/\Delta u_g$ (arb. units)")

    ax.legend(title=r"(integral error $\|J^{\mathrm{Fick}}-J^{\mathrm{ref}}\|_1"
                    r"\,/\,\|J^{\mathrm{ref}}\|_1$)",
              title_fontsize=8.5, loc=legend_loc, bbox_to_anchor=legend_anchor,
              frameon=True, framealpha=0.95,
              edgecolor="0.8", fancybox=False)

    for ext in ("pdf", "png"):
        fig.savefig(f"{out_stem}.{ext}", dpi=300)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--case", default="69g_watt", choices=sorted(CASES))
    parser.add_argument("--width", type=float, default=None,
                        help="gcu cell width h in cm used for the gradient")
    parser.add_argument("--out", default=None, help="output path without extension")
    parser.add_argument("--res", default=None,
                        help="res.m with the gcu fluxes, if not at the case's default path")
    parser.add_argument("--ylinear", action="store_true",
                        help="linear current axis (lin-log plot, file suffix _linlog)")
    args = parser.parse_args()

    case = CASES[args.case]
    width = case["default_width"] if args.width is None else args.width
    if width not in case["pairs"]:
        parser.error(f"--width must be one of {sorted(case['pairs'])}")

    if args.res is not None:
        case = dict(case, res=Path(args.res))
    data = compute(case, width)
    suffix = "_linlog" if args.ylinear else ""
    out = args.out or case["out_dir"] / f"fick_current_lethargy_h{width:g}cm{suffix}"
    loc = case.get("legend_loc_linear", "upper left") if args.ylinear else case["legend_loc"]
    loc, anchor = (loc, None) if isinstance(loc, str) else loc
    plot(data, out, legend_loc=loc, legend_anchor=anchor, ylinear=args.ylinear)
    print(f"wrote {out}.pdf / .png")


if __name__ == "__main__":
    main()
