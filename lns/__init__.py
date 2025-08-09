# lns/__init__.py

"""
LNS-solver: A Python Library for Local Navier-Stokes Simulations

This library provides a framework for simulating fluid dynamics using the Local
Navier-Stokes (LNS) equations, which are designed to be causal and physically
consistent by incorporating finite relaxation times for dissipative fluxes.
"""

__version__ = "0.1.0"

# Import key classes to the top-level package for easier access
from .core.grid import Grid
from .core.parameters import FluidParameters, LNSParameters, NumericalParameters
from .physics.eos import IdealGas
from .physics.LNS_systems.lns_1d_visc_heat import LNS1DViscousHeat
from .solver.fvm_solver import FVMSolver

print("LNS-solver package initialized.")