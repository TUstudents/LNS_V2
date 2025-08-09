# lns/physics/LNS_systems/__init__.py

"""
Specific implementations of Local Navier-Stokes (LNS) equation systems.
Each system defines the state vector, fluxes, and source terms for a
particular physical model.
"""

from .base_system import BaseSystem
from .lns_1d_visc_heat import LNS1DViscousHeat