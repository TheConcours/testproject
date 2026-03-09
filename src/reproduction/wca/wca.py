"""
WCA
"""

import numpy as np
import scipy



def P(omega, opt):
    """
    omega: float freq
    opt: One of
    1 -> N: odd  h: symmetric 
    2 -> N: even h: symmetric 
    3 -> N: odd  h: anti-symmetric 
    4 -> N: even h: anti-symmetric 
    """
    match opt:
        case 1:
            sum()
        case 2:
            np.cos(omega/2)
        case 3:
            np.sin(omega)
        case 4:
            np.sin(omega/2)

def Q(omega, opt):
    match opt:
        case 1:
            1
        case 2:
            np.cos(omega/2)
        case 3:
            np.sin(omega)
        case 4:
            np.sin(omega/2)
