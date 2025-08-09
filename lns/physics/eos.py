# lns/physics/eos.py

"""
Defines Equation of State (EOS) models.
"""

from ..core.parameters import FluidParameters

class IdealGas:
    """
    Implements the ideal gas law.
    Provides methods to compute thermodynamic variables.
    """
    def __init__(self, fluid_params: FluidParameters):
        self.fluid_params = fluid_params

    def pressure_from_rho_e_int(self, rho: float, e_int: float) -> float:
        """Computes pressure from density and specific internal energy."""
        # p = (gamma - 1) * rho * e_int
        return (self.fluid_params.gamma - 1.0) * rho * e_int

    def temperature_from_e_int(self, e_int: float) -> float:
        """Computes temperature from specific internal energy."""
        # e_int = cv * T
        return e_int / self.fluid_params.cv_gas

    def sound_speed(self, rho: float, p: float) -> float:
        """Computes the speed of sound."""
        if rho < 1e-9 or p < 1e-9:
            return 1e-9
        return (self.fluid_params.gamma * p / rho)**0.5