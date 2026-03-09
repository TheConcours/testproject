"""
reproduction
============

Provides
  1. An array object of arbitrary homogeneous items
  2. Fast mathematical operations over arrays
  3. Linear Algebra, Fourier Transforms, Random Number Generation

How to use the documentation
----------------------------
Documentation is available in two forms: docstrings provided
with the code, and a loose standing reference guide, available from
`the NumPy homepage <https://numpy.org>`_.

We recommend exploring the docstrings using
`IPython <https://ipython.org>`_, an advanced Python shell with
TAB-completion and introspection capabilities.  See below for further
instructions.

The docstring examples assume that `numpy` has been imported as ``np``::

  >>> import numpy as np

Code snippets are indicated by three greater-than signs::

  >>> x = 42
  >>> x = x + 1

Use the built-in ``help`` function to view a function's docstring::

  >>> help(np.sort)
  ... # doctest: +SKIP

For some objects, ``np.info(obj)`` may provide additional help.  This is
particularly true if you see the line "Help on ufunc object:" at the top
of the help() page.  Ufuncs are implemented in C, not Python, for speed.
The native Python help() does not know how to view their help, but our
np.info() function does.

Available subpackages
---------------------
plot
    Plotting utilities
linalg
    Core Linear Algebra Tools
fft
    Collected FFT routines
pulse
    Pulse creation tools
sim
    simulation codes

Examples
---------
Experimetns I've done with this package are available in `docs/examples`

"""

import logging
import importlib.metadata

logger = logging.getLogger(__name__)

try:
    __version__ = importlib.metadata.version("reproduction")
    from .pulse.slepian import w_sl2
    from .pulse.chebyshev1 import w_ch1
except ImportError:
    logger.error("Import error: {e}")

# from .fft import
__all__ = [
    "w_sl2",
    "w_ch1",
]
