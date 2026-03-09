"""Module for efficient integration

scipy.integrate
quad : general integrationnn
dblquad : double integral


Terms
-----
cumulative integral :
    getting an array of integrated values at each point, rather than a single total area
    e.g. scipy.integrate.cumulative_trapezoid
Gaussian quadrature :
Simpson's rule :
trapezoidal :

Links
-----
[`scipy.integrate`](https://docs.scipy.org/doc/scipy/tutorial/integrate.html)
[数値積分の方法](https://www.physics.okayama-u.ac.jp/~otsuki/lecture/CompPhys2/integ/integ_formula.html)

"""

import scipy.integrate


def integrate(y, x, dx):
    """
    Non-cumulative integration using specified method

    Methods
    -------
    romb : for equally spaced 2ᵏ+1 samples
    trapezoid
    simpson
    """

    # TODO: implement choice of method
    return scipy.integrate.simpson(y, x, dx=dx)


def cumulative_integrate(y, x, dx):
    """Cumulative integration using trapezoidal rule"""
    return scipy.integrate.cumulative_trapezoid(y, x, dx=dx)


def accumulated_phse(theta: np.ndarray):  # pyright: ignore[reportUnusedParameter]
    """ """
    scipy.integrate.cumulative_trapezoid
    np.trapz()


def phase_accumulation(theta, phi, dphi):
    pass


def integrate_phase(theta, phi, dphi, num_steps):
    pass


def nonlinear_time_frame_transform(theta, phi, dphi, num_steps):
    pass
