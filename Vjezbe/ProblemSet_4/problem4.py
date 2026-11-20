import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

data = np.loadtxt(Path(__file__).resolve().parent / 'decay.txt')

A = len(data)
B = sum(data)
neg2lnL = lambda T: 2*A*np.log(T)+2*B/T

x = np.linspace(0.5,5,500)
y = neg2lnL(x)

title = "neg2lnL"
plt.plot(x,y)
plt.title(title)
plt.xlabel("T")
plt.ylabel("-2lnL(T)")
output_path = Path(__file__).resolve().parent / f"{title}.png"
plt.savefig(output_path, dpi=300)

print("homemade max likelihood:")
indeks = np.argmin(y)
tau = x[indeks]
Lmin = y[indeks]
for i in range(500):
    if y[indeks+i]-Lmin > 1:
        sigma = x[indeks+i]-tau
        break
print(f"tau = {tau} +- {sigma}")