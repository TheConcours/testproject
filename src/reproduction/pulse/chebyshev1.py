import numpy as np
from scipy.special import chebyt
from scipy.optimize import brentq
from .util import normalize

def solve_for_x0(N, r):
    """
    Solves the equation 1 / T_{N-1}(x0) = r for x0.
    
    Parameters:
    r (float): The ratio value from your image.
    N (int): The parameter N used in the pulse definition.
    """
    # Define the Chebyshev polynomial of order N-1
    T_N_minus_1 = chebyt(N - 1)
    
    # Define the function f(x) = T_{N-1}(x) - 1/r
    # We want to find where this equals zero.
    target_val = 1.0 / r
    func = lambda x: T_N_minus_1(x) - target_val
    
    # Chebyshev polynomials T_n(x) = 1 at x=1. 
    # For r < 1, x0 will be > 1. 
    # We set a search bracket [1, 100] which is usually sufficient 
    # because Chebyshev polynomials grow exponentially outside [-1, 1].
    a=1.0
    b=1.3
    # print("target_val: " , target_val)
    # for x in np.linspace(1,2,10):
    #     print(x, func(x))
    try:
        x0_solution = brentq(func, a, b, maxiter=10000)
        # print(x0_solution)
        return x0_solution
    except ValueError:
        x0_solution = brentq(func, a, b, maxiter=10000, full_output=True)
        print(x0_solution)
        print("Error")
        print(f"func(b)")
        return "No solution found in bracket. Try increasing the upper bound."


def w_ch1_byidtft(N, r, n_fft=None, normalize_method="l8"):
    """
    Computes the IDTFT of the Chebyshev frequency response.
    
    Parameters:
    N (int): Pulse length
    r (float): Target sidelobe amplitude
    n_fft (int): FFT size (defaults to N for critical sampling)
    """
    x0 = solve_for_x0(N,r)
    if n_fft is None:
        n_fft = N
        
    # 1. Define frequency grid (normalized omega from 0 to 2*pi)
    omega = np.linspace(0, 2 * np.pi, n_fft, endpoint=False)
    
    # 2. Compute the Chebyshev Polynomial T_{N-1}
    T_N_minus_1 = chebyt(N - 1)
    
    # 3. Frequency domain expression:
    # Phase shift term
    phase_shift = np.exp(-1j * omega * (N - 1) / 2)
    # Magnitude term
    numerator = T_N_minus_1(x0 * np.cos(omega / 2))
    denominator = T_N_minus_1(x0)
    
    W_omega = phase_shift * (numerator / denominator)
    
    # 4. Perform IFFT to get time domain pulse
    w_n = np.fft.ifft(W_omega)
    
    # Return real part as the window is theoretically real
    pulse = np.real(w_n)
    # return pulse / np.max(np.abs(pulse))
    return normalize(pulse, opt=normalize_method)

#TODO This is wrong.
def w_ch1_bysummation(N, r):
    """
    Generates the Chebyshev pulse based on the following formula. (After that, their amp is normalized to 1)
    \begin{equation}
        \begin{split}
            w_{ch1}[n] &= \frac{1}{N} \biggl[ 1 + 2r \sum_{k=0}^{N_s} (-1)^k T_{N-1} \left( x_0 \cos \frac{\pi k}{N} \right) \\
            &\qquad \times \cos \left( \frac{2\pi k}{L} (n + \frac{1}{2}) \right) \biggr], \quad n = 0, 1, \dots, N-1,
        \end{split}
    \end{equation}
    
    Parameters:
    N (int): pulse length
    # L (float): Length parameter in the cosine argument
    r (float): target sidelobe amplitude
    Ns (int): Upper limit of the summation
    """

    x0 = solve_for_x0(N,r)
    Ns = (N-1)//2
    # 1+2*r*sum([(-1 if (k%2==1) else 1)*T_N_minus_1(x_0*np.cos(np.pi*k/N))*np.cos(2*np.pi*k/L*(n+1/2)) for k in range(Ns+1)])


    n_indices = np.arange(N)
    # Initialize the pulse with the constant term (1/N)
    # w = np.ones(N, dtype=float)
    
    # Define the Chebyshev polynomial of order N-1
    T_N_minus_1 = chebyt(N - 1)
    
    # Calculate the summation
    sum_part = np.zeros(N, dtype=float)
    for k in range(Ns + 1):
        # Chebyshev term: T_{N-1}(x0 * cos(pi * k / N))
        cheb_val = T_N_minus_1(x0 * np.cos(np.pi * k / N))
        
        # Cosine term: cos((2 * pi * k / L) * (n + 0.5))
        cos_term = np.cos((2 * np.pi * k / N) * (n_indices + 0.5))
        
        # Combine according to formula: (-1)^k * T * cos
        sum_part += ((-1)**k) * cheb_val * cos_term
        
    # Final assembly: (1/N) * [1 + 2r * sum]
    w = (1/N) * (1 + 2 * r * sum_part)
    return w / np.max(np.abs(w))

# w_ch1 = w_ch1_bysummation
w_ch1 = w_ch1_byidtft

if __name__ == "__main__":
    # --- Example Parameters ---
    # These are typical placeholders; adjust based on your specific application requirements
    N = [25, 25]
    r = [1e-3, 1e-4]
    pulse1 =w_ch1(N[0], r[0])
    pulse2 =w_ch1(N[1], r[1])

    # --- Visualization ---
    import matplotlib.pyplot as plt
    from plot import freq_plot, time_plot
    fig,axs = plt.subplots(1,2, figsize=(15,5))
    fig.suptitle("Comparisons b/w two Chebyshev I pulses w/ different sidelobe levels")

    ax = axs[0]
    ax,plot1,plot2 = time_plot(pulse1,pulse2,ax)
    plot1.set_label("Chebyshev I, #1")
    plot2.set_label("Chebyshev I, #2")
    ax.legend()
    ax.set_title("Time domain")
    
    ax = axs[1]
    ax,plot1,plot2 = freq_plot(pulse1,pulse2,ax)
    plot1.set_label("Chebyshev I, #1")
    plot2.set_label("Chebyshev I, #2")
    ax.legend()
    ax.set_title("Freq domain")

    plt.show()
