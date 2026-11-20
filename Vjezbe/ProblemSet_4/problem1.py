import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def plot_hist(data, title, bins=50):
    plt.figure(figsize=(8, 6))

    plt.hist(data, bins=bins, histtype="step", linewidth=1.5)

    #plt.xlabel("m [MeV]")
    plt.ylabel("# of hits")
    plt.title(title)
    title = title.replace(" ", "_")

    plt.grid(alpha=0.3)
    plt.tight_layout()

    output_path = Path(__file__).resolve().parent / f"{title}.png"
    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Histogram saved to: {output_path}")

data = np.loadtxt(Path(__file__).resolve().parent / 'decay.txt')
plot_hist(data, "hist zad 1")