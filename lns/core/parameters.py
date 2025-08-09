# lns/core/parameters.py

"""
Data classes for storing physical and numerical parameters.
"""

from dataclasses import dataclass

@dataclass
class FluidParameters:
    """Stores thermodynamic properties of the fluid."""
    gamma: float = 1.4      # Ratio of specific heats
    R_gas: float = 287.0    # Specific gas constant (J/kg.K)

    @property
    def cv_gas(self) -> float:
        """Specific heat at constant volume."""
        return self.R_gas / (self.gamma - 1.0)

@dataclass
class LNSParameters:
    """Stores transport and relaxation parameters for the LNS model."""
    mu_visc: float = 1.8e-5    # Dynamic viscosity (Pa.s)
    k_therm: float = 0.026   # Thermal conductivity (W/m.K)
    tau_sigma: float = 1e-6  # Stress relaxation time (s)
    tau_q: float = 1e-6      # Thermal relaxation time (s)

@dataclass
class NumericalParameters:
    """Stores numerical scheme parameters."""
    cfl: float = 0.5
    t_final: float = 0.1
    time_stepper: str = 'rk2'       # 'euler' or 'rk2'
    flux_scheme: str = 'hll'        # 'hll' or 'lax_friedrichs'
    reconstruction: str = 'muscl'   # 'first_order' or 'muscl'