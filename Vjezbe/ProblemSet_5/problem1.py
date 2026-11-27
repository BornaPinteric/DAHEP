import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit

F = np.array([1, 2, 3, 4, 5])
a = np.array([9.8, 21.2, 34.5, 39.9, 48.5])
sa = np.array([1.0, 1.9, 3.1, 3.9, 5.1])

a_th = lambda F, k: k*F
fit = curve_fit(a_th, F, a, p0=np.ones(1), sigma=sa)

k = fit[0][0]
sk = fit[1][0][0]
m = 1/k
sm = sk/k/k

title="mjerenja"
plt.errorbar(F, a, sa,fmt='.', label="data")
plt.plot(F, F*k, 'k--', alpha=0.7, label="m = %.3f +- %.3f"%(m,sm))
plt.plot(F, F*(k+sk), 'k--', alpha=0.4)
plt.plot(F, F*(k-sk), 'k--', alpha=0.4)
plt.legend()
plt.title(title)
plt.xlabel("F[N]")
plt.ylabel("a[m/s^2]")
output_path = Path(__file__).resolve().parent / f"{title}.png"
plt.savefig(output_path, dpi=300)