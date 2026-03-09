from .util import fft

def freq_plot(ax,pulse1,pulse2,ylim_below=-180):
    freqs, mag_1_db, mag_1 = fft(pulse1)
    _,mag_2_db, mag_2 = fft(pulse2)
    plot1, = ax.plot(freqs, mag_1_db, label=f'1st Pulse', color='royalblue')
    plot2, = ax.plot(freqs, mag_2_db, label=f'2nd Pulse', color='darkorange')

    ax.set_xlabel('Normalized Frequency (cycles/sample)')
    ax.set_ylabel('Magnitude (dB)')
    ax.set_ylim([ylim_below, 1])  # View the main lobe and side lobes
    ax.set_xlim([-.5, .5]) # Zoom in to the low frequency region
    ax.grid(True, alpha=0.3)
    # ax.legend()
    return ax,plot1,plot2

def time_plot(ax,pulse1, pulse2):
    plot1,=ax.plot(pulse1, '.-', label='1st pulse', color='royalblue')
    plot2,=ax.plot(pulse2, '.-', label='2nd pulse', color='darkorange')
    ax.set_xlabel('time (samples)')
    ax.set_ylabel('normalized amplitude')
    ax.grid(True, alpha=0.3)
    # ax.legend()
    return ax,plot1,plot2
