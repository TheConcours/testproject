from pulse.util import fft

i = 0+1J

def pe_db(g_tilde, Delta):
    freqs, mag_db = fft(g_tilde)
    closest_freq_index = np.argmin(np.abs(freqs - Delta))  # TODO is this Delta or i*Delta??
    return mag_db[closest_freq_index] 
