from reproduction.fft.fft import dtft_evalat
from reproduction.plot.plot import complex_plot
from reproduction.fft import *
from reproduction.plot import dtft_plot
import numpy as np
import matplotlib.pyplot as plt

N = 1
x = np.random.random(size=1)
# If N=1, then X=1
assert np.allclose(dtft(x)[1], x[0])

# If N=2 then X(z)=x[0]+x[1]\bar{z}
N = 2
x = np.array([1, 0])
assert np.allclose(dtft(x)[1], x[0])

# random N
N = np.random.randint(low=1, high=1000)
x = np.concat(([np.random.random()], np.zeros(shape=N - 1)))
assert np.allclose(dtft(x)[1], x[0])

# real part : cos(w)
x = np.array([1, 1, 1, 1])
fig, ax, plot = dtft_plot(x)
ax.legend()

fig, ax, (plot1, plot2) = dtft_plot(x, mag=False)
ax.legend()
plt.show()

_ = dtft_evalat(
    x=np.array([1, 2, 3, 4]), omega=2 * np.pi
)  # should give back 1+2+3+4=10
assert np.allclose(_, 10)
