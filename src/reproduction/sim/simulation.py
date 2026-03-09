"""
g~(τ) -> θ~(τ) -> θ(t) -> ε(t) -> ω₁(t) -> Φₑₓₜ(t)  (6)
"""

import numpy as np
from .integrate import cumulative_integrate


def theta_tilde(g_tilde, delta):
    """Compute θ~(τ) from g~(τ) and delta.

    g~(τ) = dθ~/dτ  (page 3, around bottom)

    Parameters
    ----------
    g_tilde : array_like
        The normalized coupling strength g~(τ).
    delta : float
        The detuning between the qubits.

    Returns
    -------
    theta_tilde : array_like
        The normalized phase accumulation θ~(τ).
    """
    return cumulative_integrate(g_tilde, delta)


def theta(theta_tilde, delta, t_final, num_steps):
    """Compute θ(t) from θ~(τ).

    θ(t) = θ~(τ) with τ = delta * t / t_final

    Parameters
    ----------
    theta_tilde : array_like
        The normalized phase accumulation θ~(τ).
    delta : float
        The detuning between the qubits.
    t_final : float
        The final time of the simulation.
    num_steps : int
        The number of time steps in the simulation.

    Returns
    -------
    theta : array_like
        The phase accumulation θ(t).
    """
    tau = np.linspace(0, delta, num_steps)
    t = tau * t_final / delta
    return np.interp(t, tau, theta_tilde)
