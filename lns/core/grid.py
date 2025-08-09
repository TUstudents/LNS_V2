# lns/core/grid.py

"""
Defines the computational grid.
"""

import numpy as np
from dataclasses import dataclass, field

@dataclass
class Grid:
    """A simple 1D Cartesian grid."""
    nx: int  # Number of physical cells
    lx: float  # Domain length
    
    dx: float = field(init=False)
    x_centers: np.ndarray = field(init=False)
    x_interfaces: np.ndarray = field(init=False)

    def __post_init__(self):
        """Calculate derived grid properties."""
        self.dx = self.lx / self.nx
        self.x_centers = np.linspace(self.dx / 2, self.lx - self.dx / 2, self.nx)
        self.x_interfaces = np.linspace(0, self.lx, self.nx + 1)