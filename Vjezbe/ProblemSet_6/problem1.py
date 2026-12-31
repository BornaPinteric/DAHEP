import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import norm

def exp_rand_sum():
    exp_beta_array = np.linspace(0.1, 3, 100)
    return sum([np.random.exponential(scale=b) for b in exp_beta_array])

def gauss_rand_sum():
    gauss_mu_array = np.linspace(0, 100, 100)
    gauss_sigma = 5
    return sum([np.random.normal(loc=m, scale=gauss_sigma) for m in gauss_mu_array])

def poiss_rand_sum():
    poiss_lambda_array = np.linspace(1, 100, 100)
    return sum([np.random.poisson(lam=l) for l in poiss_lambda_array])

def clt_mu_sigma():
    exp_beta_array = np.linspace(0.1, 3, 100)
    gauss_mu_array = np.linspace(0, 100, 100)
    gauss_sigma = 5
    poiss_lambda_array = np.linspace(1, 100, 100)

    mu = sum(exp_beta_array) + sum(gauss_mu_array) + sum(poiss_lambda_array)
    var = sum(b*b for b in exp_beta_array) + 100*gauss_sigma**2 + sum(poiss_lambda_array)

    return mu, np.sqrt(var)

def plot_hist(hist_data, func, title, bins=50):
    plt.figure(figsize=(8, 6))

    x_min = min(hist_data)
    x_max = max(hist_data)
    X = np.linspace(x_min, x_max, 100)
    Y = func(X)

    plt.hist(hist_data, bins=bins, histtype="step", linewidth=1.5, density=True, label="generated")

    plt.plot(X, Y, label="CLT")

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

N = 10000
data = np.zeros(N)

for i in range(N):
    data[i] += exp_rand_sum()
    data[i] += gauss_rand_sum()
    data[i] += poiss_rand_sum()

mu_clt, sigma_clt = clt_mu_sigma()
print(f"theo: {mu_clt}, {sigma_clt}")
print(f"data: {np.mean(data)}, {np.std(data)}")
plot_hist(data, norm(loc=mu_clt, scale=sigma_clt).pdf, "central limit theorem")