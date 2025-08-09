# lns/physics/__init__.py

"""
Physics modules for the LNS-solver, defining equations of state,
transport properties, and the specific LNS system equations.
"""

from .eos import IdealGas
from .transport import ConstantTransport
from .LNS_systems.base_system import BaseSystem
from .LNS_systems.lns_1d_visc_heat import LNS1DViscousHeat