# lns/core/state.py

"""
Defines the StateVector (Q) and PrimitiveState (P) classes for a 1D LNS system.
"""

import numpy as np
from .parameters import FluidParameters

class StateVector:
    """Manages the vector of conserved variables Q."""
    def __init__(self, rho, m_x, E_T, q_x, s_xx):
        self.rho = rho
        self.m_x = m_x
        self.E_T = E_T
        self.q_x = q_x
        self.s_xx = s_xx
        self.array = np.array([rho, m_x, E_T, q_x, s_xx])

    @classmethod
    def from_array(cls, arr):
        return cls(arr[0], arr[1], arr[2], arr[3], arr[4])

    def to_primitive(self, fluid_params: FluidParameters):
        """Converts this conserved state to a primitive state."""
        rho = self.rho if self.rho > 1e-9 else 1e-9
        u_x = self.m_x / rho
        e_int = (self.E_T / rho) - 0.5 * u_x**2
        e_int = e_int if e_int > 1e-9 else 1e-9
        
        T = e_int / fluid_params.cv_gas
        p = rho * fluid_params.R_gas * T
        
        return PrimitiveState(rho, u_x, p, T, self.q_x, self.s_xx)

class PrimitiveState:
    """Manages the vector of primitive variables P and fluxes."""
    def __init__(self, rho, u_x, p, T, q_x, s_xx):
        self.rho = rho
        self.u_x = u_x
        self.p = p
        self.T = T
        self.q_x = q_x
        self.s_xx = s_xx
        self.array = np.array([rho, u_x, p, T, q_x, s_xx])

    def to_conserved(self, fluid_params: FluidParameters):
        """Converts this primitive state to a conserved state."""
        m_x = self.rho * self.u_x
        e_int = fluid_params.cv_gas * self.T
        E_T = self.rho * e_int + 0.5 * self.rho * self.u_x**2
        
        return StateVector(self.rho, m_x, E_T, self.q_x, self.s_xx)