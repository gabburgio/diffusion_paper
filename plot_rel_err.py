"""Per-group relative error of Fick's-law currents with respect to the tallied current.

For each energy group g the Fick current  J_g = sum_h D_gh * (-dphi_h/dx)  is built
with three diffusion coefficients and compared with the reference net current
tallied by Serpent on the surface x = 4 cm:

    os   out-scatter (infinite-medium) D_g = 1/(3 Sigma_tr,g)   [INF_DIFFCOEF]
    mg   multigroup P1 matrix D = (1/3) (Sigma_t - Sigma_s1^T)^-1  [from INF_TOT, INF_SP1]
    cmm  cumulative migration method D_g                         [CMM_DIFFCOEF]

All coefficients come from the infinite-medium CMM run; the flux gradient is a
central finite difference between two gcu cells of width h placed on either
side of the current surface.

The figure shows eps_g = (J_g^Fick - J_g^ref) / J_g^ref.  The legend also gives
the integral error ||J^Fick - J^ref||_1 / ||J^ref||_1 (the number the earlier
current plots carried), which is the current-weighted mean of |eps_g|.
The gray band is the +/- 2 sigma Monte Carlo uncertainty of the ratio
J^Fick/J^ref, combining the detector error of J^ref and the error of the
finite-difference gradient in quadrature (tallies treated as independent; the
uncertainty of D, <= 0.13 %, is neglected).

Usage
    python plot_rel_err.py                 # 69g_watt, 0.1 cm cells (default)
    python plot_rel_err.py --width 0.7     # same case, 0.7 cm cells
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import serpentTools as srp
from matplotlib.ticker import LogLocator, NullFormatter

REPO = Path(__file__).resolve().parent

# Cases. `pairs` maps cell width h (cm) -> (inner, outer) gcu universes that
# straddle the current surface.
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
    ),
}

# Drawing order = legend order. CMM last so it sits on top.
# Colors: CVD-validated categorical trio (orange / aqua / blue); line style is
# a second encoding so the curves stay distinguishable in grayscale print.
METHODS = {
    "os": dict(label="Out-scatter", color="#f47230", ls=(0, (4, 1.5))),
    "mg": dict(label="Multigroup matrix", color="#00b894", ls=(0, (1, 1))),
    "cmm": dict(label="CMM", color="#257de0", ls="-"),
}


def p1_matrix_diffcoef(sigma_t, sigma_s1):
    """(1/3) (diag(Sigma_t) - Sigma_s1^T)^-1, i.e. the closed form of the
    Neumann series (1/3) Lambda sum_n (Sigma_s1^T Lambda)^n used in multi.py.

    sigma_s1[g, g'] is the P1 scattering g -> g'.
    """
    return np.linalg.inv(np.diag(sigma_t) - sigma_s1.T) / 3.0


def compute(case, width):
    """Return energy edges (ascending), reference current and Fick currents
    (ascending energy), and the relative 1-sigma uncertainty of J^Fick/J^ref."""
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
    f_in, f_out = inner.infExp["infFlx"], outer.infExp["infFlx"]
    u_in, u_out = inner.infUnc["infFlx"], outer.infUnc["infFlx"]
    minus_grad = (f_in - f_out) / width**2
    grad_relunc = np.hypot(f_in * u_in, f_out * u_out) / np.abs(f_in - f_out)

    # Reference current. Detector bins run thermal -> fast: flip to fast -> thermal.
    det = srp.read(str(case["det"])).detectors["curr"]
    j_ref = -np.flip(np.asarray(det.tallies))
    j_ref_relunc = np.flip(np.asarray(det.errors))

    j_fick = {k: d @ minus_grad for k, d in D.items()}

    # Return everything in ascending energy for plotting with stairs().
    return dict(
        edges=edges[::-1],
        j_ref=j_ref[::-1],
        j_fick={k: v[::-1] for k, v in j_fick.items()},
        ratio_relunc=np.hypot(j_ref_relunc, grad_relunc)[::-1],
    )


def plot(data, out_stem):
    edges, j_ref = data["edges"], data["j_ref"]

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
        "axes.unicode_minus": True,
    })
    fig, ax = plt.subplots(figsize=(7.0, 4.2), layout="constrained")

    # +/- 2 sigma statistical band around zero.
    band = 200.0 * data["ratio_relunc"]
    ax.stairs(band, edges, baseline=-band, fill=True, color="0.86", lw=0,
              label=r"$\pm 2\sigma$ statistical", zorder=1)
    ax.axhline(0.0, color="0.25", lw=0.6, zorder=2)

    for key, style in METHODS.items():
        j = data["j_fick"][key]
        eps = 100.0 * (j / j_ref - 1.0)
        integral = 100.0 * np.abs(j - j_ref).sum() / np.abs(j_ref).sum()
        ax.stairs(eps, edges, baseline=None, color=style["color"], ls=style["ls"],
                  lw=1.3, label=f"{style['label']} ({integral:.1f} %)", zorder=3)

    ax.set_xscale("log")
    ax.set_xlim(edges[0], edges[-1])
    ax.xaxis.set_major_locator(LogLocator(base=10, numticks=20))
    ax.xaxis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10), numticks=20))
    ax.xaxis.set_minor_formatter(NullFormatter())

    ax.grid(True, which="major", color="0.88", lw=0.5)
    ax.set_axisbelow(True)
    ax.set_xlabel("Energy (MeV)")
    ax.set_ylabel(r"$(J_g^{\mathrm{Fick}} - J_g^{\mathrm{ref}})\,/\,J_g^{\mathrm{ref}}$  (%)")

    handles, labels = ax.get_legend_handles_labels()
    # Methods first, uncertainty band last.
    order = list(range(1, len(handles))) + [0]
    ax.legend([handles[i] for i in order], [labels[i] for i in order],
              title=r"Diffusion coefficient (integral $L_1$ error)",
              title_fontsize=9, loc="upper left", frameon=True, framealpha=0.95,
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
    args = parser.parse_args()

    case = CASES[args.case]
    width = case["default_width"] if args.width is None else args.width
    if width not in case["pairs"]:
        parser.error(f"--width must be one of {sorted(case['pairs'])}")

    data = compute(case, width)
    out = args.out or case["out_dir"] / f"fick_rel_err_h{width:g}cm"
    plot(data, out)
    print(f"wrote {out}.pdf / .png")


if __name__ == "__main__":
    main()
