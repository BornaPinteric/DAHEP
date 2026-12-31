import uproot
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.integrate import simpson

def plot_hist(hist_data, hist_weight, hist_data2, title, bins=100):
    plt.figure(figsize=(8, 6))

    plt.hist(hist_data, bins=bins, histtype="step", linewidth=1.5, density=True, label="D signal")
    plt.hist(hist_data, weights=hist_weight, bins=bins, histtype="step", linewidth=1.5, density=True, label="weighted D signal")
    plt.hist(hist_data2, bins=bins, histtype="step", linewidth=1.5, density=True, label="D background")

    plt.xlabel("")
    plt.ylabel("% of hits")
    plt.title(title)
    plt.legend()
    title = title.replace(" ", "_")

    plt.grid(alpha=0.3)
    plt.tight_layout()

    output_path = Path(__file__).resolve().parent / f"{title}.png"
    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Histogram saved to: {output_path}")

def plot_curves(data1, data2, title):
    plt.figure(figsize=(8, 6))

    x = data1[0]
    y = data1[1]
    plt.plot(x, y, label='summation')
    print(f"auc for summation: {abs(simpson(y, x=x))}")

    x = data2[0]
    y = data2[1]
    plt.plot(x, y, label='hist integration')
    print(f"auc for hist integration: {abs(simpson(y, x=x))}")

    plt.xlabel("background eff")
    plt.ylabel("signal eff")
    plt.title(title)
    plt.legend()
    title = title.replace(" ", "_")

    plt.grid(alpha=0.3)
    plt.tight_layout()

    output_path = Path(__file__).resolve().parent / f"{title}.png"
    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Curve saved to: {output_path}")

def roc_sum(sig, bg, N):
    X = np.zeros(N)
    Y = np.zeros(N)

    M_sig = len(sig)
    M_bg = len(bg)

    for i, t in enumerate(np.linspace(0, 1, N)):
        Y[i] = len(sig[sig >= t]) / M_sig
        X[i] = len(bg[bg >= t]) / M_bg

    return X, Y

def roc_hist(sig, bg, N):
    edges = np.linspace(0, 1, N)

    y_hist, _ = np.histogram(sig, bins=edges, density=True)
    x_hist, _ = np.histogram(bg, bins=edges, density=True)

    X = np.cumsum(x_hist[::-1]) / np.sum(x_hist)
    Y = np.cumsum(y_hist[::-1]) / np.sum(y_hist)

    return X, Y

# signal
file = uproot.open(Path(__file__).resolve().parent / "ggH125_ZZ4lAnalysis.root")

tree = file["ZZTree/candTree"]
hist = file["ZZTree/Counters"]

sig_p = tree["p_GG_SIG_ghg2_1_ghz1_1_JHUGen"].array(library="np")
bg_p = tree["p_QQB_BKG_MCFM"].array(library="np")

kin_disc = 1 / (1 + bg_p / sig_p)

sigma = tree["xsec"].array(library="np")
w = tree["overallEventWeight"].array(library="np")
values, _ = hist.to_numpy()
sum_w = values[39]

weight = 137000 * sigma * w / sum_w

# background
file = uproot.open(Path(__file__).resolve().parent / "ZZ4lAnalysis.root")

tree = file["candTree"]

sig_p = tree["p_GG_SIG_ghg2_1_ghz1_1_JHUGen"].array(library="np")
bg_p = tree["p_QQB_BKG_MCFM"].array(library="np")

kin_disc_2 = 1 / (1 + 70 * bg_p / sig_p)

#plot_hist(kin_disc, weight, kin_disc_2, "kinematic discriminator histogram")

N = 101
plot_curves(roc_sum(kin_disc, kin_disc_2, N), roc_hist(kin_disc, kin_disc_2, N), "roc curve")