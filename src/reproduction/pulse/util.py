import numpy as np
from scipy.signal import find_peaks


def fft(pulse, extra_bins=3):
    """
    Returns
    -------
    freqs
    mag_db
    mag[0]
    """
    # n_fft = 2048
    n_fft = 2 ** int(extra_bins + np.ceil(np.log2(len(pulse))))
    # print(n_fft)
    freqs = np.fft.fftshift(np.fft.fftfreq(n=n_fft))
    # Compute FFT and shift zero-frequency to the center
    mag = np.fft.fftshift(np.fft.fft(pulse, n=n_fft))
    # We normalize the magnitude to 0 dB for easier comparison
    mag_db = 20 * np.log10(np.abs(mag))  # / np.max(np.abs(mag)))
    return freqs, mag_db, mag


def normalize(pulse, opt="l8"):
    match opt:
        case "l1":
            return normalize_l1(pulse)
        case _:
            return normalize_l8(pulse)


def normalize_l1(pulse):
    l1_norm = np.trapezoid(np.abs(pulse))
    if l1_norm == 0:
        return pulse
    return pulse / l1_norm


def normalize_l8(pulse):
    """
    l_\\infty norm
    """
    return pulse / np.max(np.abs(pulse))


def find_sidelobe_height(pulse):
    # 1. Compute the normalized magnitude spectrum in dB
    # Zero-padding (n_fft) is crucial for accurate peak detection
    # spectrum = np.abs(np.fft.rfft(pulse, n=n_fft))
    # spectrum_db = 20 * np.log10(spectrum / np.max(spectrum))

    # 2. Find all peaks (local maxima)
    # We set a minimum height to ignore extreme noise/numerical floor
    # peaks, properties = find_peaks(spectrum_db, height=-120)
    freqs, mag_db, mag = fft(pulse)
    peaks, properties = find_peaks(mag_db, height=-120)
    peak_heights = mag_db[peaks]

    return np.max(peak_heights[1:])


def find_zero_crossing(pulse, gamma, n_fft=4096):
    """
    gamma: error threshold level
    """
    spectrum = np.abs(np.fft.rfft(pulse, n=n_fft))
    spectrum_db = 20 * np.log10(spectrum / np.max(spectrum))
    freqs = np.fft.rfftfreq(n_fft)
    index = np.where(np.diff(np.sign(spectrum_db - gamma)) != 0)[0][-1]
    return freqs[index]
