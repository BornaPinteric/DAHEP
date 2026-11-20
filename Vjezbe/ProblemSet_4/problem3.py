import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

L = lambda T: np.exp(-1/T)/T

x = np.linspace(0.5,5,100)
y = L(x)

title = "1_sample_likelihood_function"
plt.plot(x,y,label="t=1")
plt.title(title)
plt.legend()
plt.xlabel("T")
plt.ylabel("L(T)=f(1;T)")
output_path = Path(__file__).resolve().parent / f"{title}.png"
plt.savefig(output_path, dpi=300)