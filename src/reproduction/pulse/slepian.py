"""
Implementation of Appendix F section 1 of
Ding et al Pulse Design of Baseband Flux Control for (2024)
"""
from scipy.signal import windows
import numpy as np
from .util import normalize

def w_sl(k,N, NW, return_ratios=False, normalize_method = "l8"):
    """
    Implementation of the Appendix F 1 The Slepian pulses.
    Generates a finite length Discrete Slepian Pulse.
    
    Parameters:
    N (int): The length of the signal (number of samples).
    NW (float): The time-bandwidth product. 
                Commonly, W (mainlobe width) = NW / N.
    """
    # dpss returns the sequences and their corresponding eigenvalues (concentration ratios)
    # we take the first one [0] as it has the highest energy concentration
    slepian_pulse, eigenvalues = windows.dpss(N, NW, Kmax=k+1, return_ratios=True)
    # Extracting the k-th pulse
    pulse = slepian_pulse[k]
    eigenvalue = eigenvalues[k]
    # Normalize the amp
    # pulse = pulse / np.max(np.abs(pulse))
    pulse = normalize(pulse, opt=normalize_method)
    
    if return_ratios:
        return pulse, eigenvalue
    else:
        return pulse

w_sl1 = lambda N,NW,return_ratios=False,normalize_method="l8" : w_sl(0, N, NW, return_ratios=return_ratios, normalize_method=normalize_method)
w_sl2 = lambda N,NW,return_ratios=False,normalize_method="l8" : w_sl(1, N, NW, return_ratios=return_ratios, normalize_method=normalize_method)


# Test code
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    from plot import time_plot, freq_plot
    # --- Parameters ---
    N = 25      # Signal length
    NW = 3.0     # Time-bandwidth product (Higher NW means wider main lobe, better concentration)
    W = NW/N

    # --- Visualization ---
    fig, axs = plt.subplots(1,2,figsize=(15,5))
    ## --- Time domain ----
    ax = axs[0]
    pulse1,ratio1 = w_sl1(N,NW,return_ratios=True)
    pulse2,ratio2 = w_sl2(N,NW,return_ratios=True)
    ax,plot1,plot2=time_plot(pulse1,pulse2, ax)
    plot1.set_label('1st slepian')
    plot2.set_label('2nd slepian')
    ax.set_title("Time domain")
    ax.legend()

    ## --- Freq domain ----
    ax = axs[1]
    ax, plot1, plot2 = freq_plot(pulse1, pulse2, ax)
    plot1.set_label('1st slepian')
    plot2.set_label('2nd slepian')
    ax.set_title("Freq domain")
    ax.legend()

    fig.suptitle(f'First and Second Slepain Pulses\nN={N}, NW={NW}')
    plt.show()
    print(
        f"""\
        ratio1: {ratio1:.10f}
        ratio2: {ratio2:.10f}
        """
    )
