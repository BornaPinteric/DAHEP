import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

F = np.array([1, 2, 3, 4, 5])
a = np.array([9.8, 21.2, 34.5, 39.9, 48.5])
sa = np.array([1.0, 1.9, 3.1, 3.9, 5.1])

f_aF = lambda F, k: k*F
chi2 = lambda k: sum( np.square(a - f_aF(F, k)) / np.square(sa) )

x_sample = np.linspace(5,15,100)
y_sample = np.array([chi2(i) for i in x_sample])

print("homemade chi square:")
indeks = np.argmin(y_sample)
k = x_sample[indeks]
chi2min = y_sample[indeks]
for i in range(500):
    if y_sample[indeks+i]-chi2min > 1:
        sk = x_sample[indeks+i]-k
        break
m = 1/k
sm = sk/k/k
print(f"m = {m} +- {sm}")

title = "chi_square"
plt.plot(x_sample,y_sample,label="chi2(k)")
plt.axhline(chi2min+1,c='k',ls='--',alpha=0.5,label="k = %.2f +- %.2f"%(k,sk))
plt.axvline(k,c='k',ls='--',alpha=0.5)
plt.axvline(k+sk,c='k',ls='--',alpha=0.5)
plt.axvline(k-sk,c='k',ls='--',alpha=0.5)
plt.title(title)
plt.legend()
plt.xlabel("k")
plt.ylabel("chi^2")
output_path = Path(__file__).resolve().parent / f"{title}.png"
plt.savefig(output_path, dpi=300)