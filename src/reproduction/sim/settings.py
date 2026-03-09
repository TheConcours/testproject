import numpy as np


class SimulationSettings:
    """Two capacitively coupled transmon qubits simulation parameters.

    QB1: flux-tunable with omega1 (measured in GHz)
    QB2: fixed frequency omega2 (GHz)

    System Hamiltonian:
    H = 0.5 * omega1 * sigma_z1 + 0.5 * omega2 * sigma_z2
        + g * (sigma_plus1 * sigma_minus2 + sigma_minus1 * sigma_plus2)
    """

    # These are in GHz, will be converted to rad/µs in __init__
    DEFAULTS = {
        "omega1": 5.8,  # GHz
        "omega2": 4.7,  # GHz
        "alpha1": -0.3,  # GHz
        "alpha2": -0.3,  # GHz
        "g": 10 * np.sqrt(2) * 1e-3,  # GHz
    }

    def __init__(
        self,
        omega1=None,
        omega2=None,
        alpha1=None,
        alpha2=None,
        g=None,
    ):
        """Initialize simulation settings.

        Parameters
        ----------
        omega1 : float, optional
            Initial frequency of qubit 1 in rad/µs. Defaults to 5.8 GHz.
        omega2 : float, optional
            Frequency of qubit 2 in rad/µs. Defaults to 4.7 GHz.
        alpha1 : float, optional
            Anharmonicity of qubit 1 in rad/µs. Defaults to -0.33 GHz.
        alpha2 : float, optional
            Anharmonicity of qubit 2 in rad/µs. Defaults to -0.33 GHz.
        g : float, optional
            Coupling strength between qubits in rad/µs. Defaults to 0.02 GHz.
        """
        self.omega1 = self._to_rad_per_us(omega1 or self.DEFAULTS["omega1"])
        self.omega2 = self._to_rad_per_us(omega2 or self.DEFAULTS["omega2"])
        self.alpha1 = self._to_rad_per_us(alpha1 or self.DEFAULTS["alpha1"])
        self.alpha2 = self._to_rad_per_us(alpha2 or self.DEFAULTS["alpha2"])
        self.g = self._to_rad_per_us(g or self.DEFAULTS["g"])

    @staticmethod
    def _to_rad_per_us(ghz_value):
        """Convert frequency from GHz to rad/µs."""
        return ghz_value * 2 * np.pi * 1e3

    def __repr__(self):
        return (
            f"SimulationSettings("
            f"omega1={self.omega1:.3f}, "
            f"omega2={self.omega2:.3f}, "
            f"alpha1={self.alpha1:.3f}, "
            f"alpha2={self.alpha2:.3f}, "
            f"g={self.g:.3f})"
        )
