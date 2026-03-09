from .util import find_zero_crossing
from ..pulse.slepian import w_sl2
from scipy.optimize import minimize
import numpy as np

INF = float("inf")
eps = 1e-11

def optimize_NW(N,gamma=-10):
    """
    Parameters
    ----------
    N: int pulse length
    gamma: float level

    Returns
    -------
    optimized NW product (float)
    """
    W_min = 0.01
    W_max = 0.2
    candidate = (INF,INF)
    for NW in np.linspace(N*W_min, N*W_max, 200):
        pulse = w_sl2(N, NW)
        freq = find_zero_crossing(pulse, gamma=-10)
        if freq < candidate[1]:
            candidate = (NW, freq)
    return candidate[0]

def search(N, gamma):
    NW, freq = optimize_NW(N, gamma)
    init_pulse = w_sl2(N, NW)
    result = minimize(lambda x : find_zero_crossing(x, gamma), init_pulse) #, method="Nelder-Mead")
    return init_pulse, result

def omega_star(pulse, gamma):
    """Find the threshold ω*

    ω* = min { ωₐ: ∀ω ≥ ωₐ |G(exp(iω))| ⩽ γ }
    ![](../../../images/statement3.png)

    Parameters
    ----------
    pulse: npt.NDArray[np.float64]
        pulse sequence
    gamma: float
        γ, error threshold level

    Returns
    -------
    omega_star: float
        ω*

    """
    return find_zero_crossing(pulse, gamma)
