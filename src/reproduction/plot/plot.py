from matplotlib.axes._axes import Axes


from typing import Tuple
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
import matplotlib.pyplot as plt

from ..fft.fft import fft, dtft


def freq_plot(
    ax: Axes, pulse1: np.ndarray, pulse2: np.ndarray, ylim_below: float = -180
) -> Tuple[Axes, Line2D, Line2D]:
    """Plot frequency response of two pulses.

    Computes FFT of input pulses and plots their magnitude responses in dB
    on a normalized frequency axis.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        Axes object to plot on.
    pulse1 : array_like
        First pulse signal array.
    pulse2 : array_like
        Second pulse signal array.
    ylim_below : float, optional
        Lower limit for y-axis magnitude range in dB. Default is -180.

    Returns
    -------
    ax : matplotlib.axes.Axes
        Axes object with the frequency plot.
    plot1 : matplotlib.lines.Line2D
        Line object for first pulse frequency response.
    plot2 : matplotlib.lines.Line2D
        Line object for second pulse frequency response.
    """
    freqs, mag_1_db, mag_1 = fft(pulse1)
    _, mag_2_db, mag_2 = fft(pulse2)
    (plot1,) = ax.plot(freqs, mag_1_db, label="1st Pulse", color="royalblue")
    (plot2,) = ax.plot(freqs, mag_2_db, label="2nd Pulse", color="darkorange")

    ax.set_xlabel("Normalized Frequency (cycles/sample)")
    ax.set_ylabel("Magnitude (dB)")
    ax.set_ylim([ylim_below, 1])  # View the main lobe and side lobes
    ax.set_xlim([-0.5, 0.5])  # Zoom in to the low frequency region
    ax.grid(True, alpha=0.3)
    # ax.legend()
    return ax, plot1, plot2


fft_plot = freq_plot


def time_plot(
    ax: Axes, pulse1: np.ndarray, pulse2: np.ndarray
) -> Tuple[Axes, Line2D, Line2D]:
    """Plot two pulses in the time domain.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        Axes object to plot on.
    pulse1 : array_like
        First pulse signal array.
    pulse2 : array_like
        Second pulse signal array.

    Returns
    -------
    ax : matplotlib.axes.Axes
        Axes object with the time-domain plot.
    plot1 : matplotlib.lines.Line2D
        Line object for first pulse.
    plot2 : matplotlib.lines.Line2D
        Line object for second pulse.
    """
    (plot1,) = ax.plot(pulse1, ".-", label="1st pulse", color="royalblue")
    (plot2,) = ax.plot(pulse2, ".-", label="2nd pulse", color="darkorange")
    ax.set_xlabel("time (samples)")
    ax.set_ylabel("normalized amplitude")
    ax.grid(True, alpha=0.3)
    # ax.legend()
    return ax, plot1, plot2


def dtft_plot(
    pulse: np.ndarray, mag=True
) -> Tuple[Figure, Axes, list[Line2D] | Tuple[list[Line2D], list[Line2D]]]:
    """Plot two pulses in the time domain.

    Args:
        pulse: array_like
            First pulse signal array.
        mag: boolean default True
            if True, the magnitude of DTFT is plotted.
            Otherwise, the complex plot of DTFT is returned.

    Returns:
        tuple: (fig, ax, plot)
    """
    x, _y = dtft(pulse)
    y = np.abs(_y)
    if mag == False:
        return complex_plot(x, _y)
    fig, ax = plt.subplots()
    plot = ax.plot(x / (2 * np.pi), y, ".-", label="pulse", color="royalblue")
    ax.set_xlabel("$omega/2\pi$")
    ax.set_ylabel("Amplitude")
    # ax.grid(True, alpha=0.3)
    # ax.legend()
    return fig, ax, plot


def complex_plot(
    x: np.ndarray, y: np.ndarray
) -> tuple[Figure, Axes, tuple[list[Line2D], list[Line2D]]]:
    """Plot complex data

    Parameters
    ----------
    x : array_like
        x-axis real data
    y : array_like
        y-axis complex data
    """
    fig, ax = plt.subplots()
    plot1 = ax.plot(x, y.real, label="Real")
    plot2 = ax.plot(x, y.imag, label="Imaginary")
    return fig, ax, (plot1, plot2)
