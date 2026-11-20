import numpy as np
from iminuit import Minuit
from pathlib import Path

data = np.loadtxt(Path(__file__).resolve().parent / 'decay.txt')

A = len(data)
B = sum(data)
neg2lnL = lambda T: 2*A*np.log(T)+2*B/T

m = Minuit(neg2lnL, T=1.0)
m.limits["T"] = (0.5, 5)

m.migrad()
m.hesse()

print("iminuit max likelihood:")
print(f"tau = {m.values["T"]} +- {m.errors["T"]}")