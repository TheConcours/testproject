import numpy as np
from scipy.signal import find_peaks

def fft(pulse, extra_bins=3):
    """
    Returns
    -------
    freqs
    mag_db
    mag
    """
    # n_fft = 2048
    n_fft = 2**int(extra_bins+np.ceil(np.log2(len(pulse))))
    # print(n_fft)
    freqs = np.fft.fftshift(np.fft.fftfreq(n=n_fft))
    # Compute FFT and shift zero-frequency to the center
    mag = np.fft.fftshift(np.fft.fft(pulse, n=n_fft))
    # We normalize the magnitude to 0 dB for easier comparison
    mag_db = 20 * np.log10(np.abs(mag))# / np.max(np.abs(mag)))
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
    return pulse/l1_norm

def normalize_l8(pulse):
    """
    l_\infty norm
    """
    return pulse/np.max(np.abs(pulse))

def find_sidelobe_height(pulse):
    freqs, mag_db, mag = fft(pulse)
    peaks, properties = find_peaks(mag_db, height=-120)
    peak_heights = mag_db[peaks]

    return np.max(peak_heights[1:])

def find_zero_crossing(pulse, gamma):
    """
    gamma: error threshold level
    """
    freqs, mag_db, mag = fft(pulse)
    # The last index where mag < gamma relation changes sign
    index = np.where(np.diff(np.sign(mag - gamma)) != 0)[0][-1]
    return freqs[index]

def omega(pulse, gamma):
    return find_zero_crossing(pulse, gamma)

