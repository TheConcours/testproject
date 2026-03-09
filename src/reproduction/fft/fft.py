"""
scipy.fft.fft:
scipy.fft.ifft
scipy.fft.rfft: More efficient since it knows the input is real-valued.
scipy.fft.fftfreq

"""

import scipy.fft
from scipy.signal import freqz
import numpy as np


def fft(pulse, extra_bins=0):
    """FFT implementation using scipy

    Parameters
    ----------
    pulse: ndarray
        Discrete-time pulse for which we calculate the FFT.
    extra_bins: int, default 0
        (number of bins) = (default) * 2^(extra_bins)

    Returns
    -------
    freqs : ndarray
        Frequency axis corresponding to the FFT output.
        Starts from -.5 and ends at .5 like:
        -.5, -.49, -.48 ... , .49, .5
    mag_db : ndarray
        Magnitude of the FFT in decibels (dB). Computed as
                20 log₁₀( |𝓕[pulse]| )
        Note that this is not normalized to 0 dB.
    mag : ndarray
        Complex FFT output.

    Notes
    -----
    The FFT 𝓕 is computed using zero-padding to increase frequency resolution.

    """
    # n_fft = 2048
    # n_fft = 2 ** int(extra_bins + np.ceil(np.log2(len(pulse))))
    n_fft = len(pulse) * 2**extra_bins
    # freqs = np.fft.fftshift(np.fft.fftfreq(n=n_fft))
    freqs = scipy.fft.fftshift(scipy.fft.fftfreq(n=n_fft))
    # Compute FFT and shift zero-frequency to the center
    mag = scipy.fft.fftshift(scipy.fft.fft(pulse, n=n_fft))
    # We normalize the magnitude to 0 dB for easier comparison
    mag_db = 20 * np.log10(np.abs(mag))  # / np.max(np.abs(mag)))
    return freqs, mag_db, mag


def ifft(mag, original_length):
    """Inverse FFT implementation using scipy

    Parameters
    ----------
    mag: ndarray
        Frequency-domain representation (FFT output).
    original_length: int
        Length of the original time-domain signal before FFT.

    Returns
    -------
    pulse : ndarray
        Reconstructed discrete-time pulse from the inverse FFT.

    Notes
    -----
    The inverse FFT 𝓕⁻¹ is computed and truncated to the original signal length.

    """
    # Compute inverse FFT
    pulse = scipy.fft.ifft(scipy.fft.ifftshift(mag))
    # Truncate to original length
    pulse = pulse[:original_length]
    return pulse


def dtft(x):
    """Discrete-Time Fourier Transform (DTFT) implementation using scipy

       jω                -jω              -jωN
    X(e  ) = x[0] + x[1]e    + ... + x[N]e

    Parameters
    ----------
    x: ndarray
        Discrete-time pulse for which we calculate the DTFT.
        len(x) = N

    Returns
    -------
    ω : ndarray
        The frequencies at which X was computed. Normalized to the range [0,π)
    X : ndarray
         Frequency response as complex numbers
    """
    return scipy.signal.freqz(x)


def goertzel_algorithm(signal, freq, sample_rate):
    """
    Goertzel Algorithm
    """
    pass


def dtft_evalat(x, omega):
    """Evaluate X[e^(iω)] at given ω

    Parameters
    ----------
    x : np.ndarray
        A finite length pulse whose DTFT to be calculated
    omega : float
        An angular frequency at which X is evaluated

    Returns
    -------
    X_ejω
    """

    reduced_omega = omega % np.pi
    w, X = dtft(x)
    idx = (np.abs(w - reduced_omega)).argmin()
    return float(X[idx])
