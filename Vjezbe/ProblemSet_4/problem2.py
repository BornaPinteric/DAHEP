import numpy as np
import matplotlib.pyplot as plt
import scipy
from pathlib import Path

pdf = lambda t, T: np.exp(-t/T)/T

x = np.linspace(0,10,100)
y1 = pdf(x, 0.5)
y2 = pdf(x, 1)
y3 = pdf(x, 2)

title = "decay_rate_pdf"
plt.plot(x,y1,label="T=0.5")
plt.plot(x,y2,label="T=1")
plt.plot(x,y3,label="T=2")
plt.title(title)
plt.legend()
plt.xlabel("t")
plt.ylabel("f(t;T)")
output_path = Path(__file__).resolve().parent / f"{title}.png"
plt.savefig(output_path, dpi=300)

print(f"Vjerojatnost za t<=1s za T=2s je {100*round(scipy.integrate.quad(lambda t: pdf(t,2), 0, 1)[0], 4)}%")