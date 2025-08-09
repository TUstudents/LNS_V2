#!/bin/bash

# A script to generate the directory structure and empty files for the LNS-solver project.

echo "Creating LNS-solver project structure..."

# Top-level directory
#mkdir -p lns_solver
#cd lns_solver

# Main library directory
mkdir -p lns
touch lns/__init__.py

# Core components
mkdir -p lns/core
touch lns/core/__init__.py
touch lns/core/state.py
touch lns/core/grid.py
touch lns/core/parameters.py

# Physics components
mkdir -p lns/physics
touch lns/physics/__init__.py
touch lns/physics/eos.py
touch lns/physics/transport.py

# Physics - LNS systems submodule
mkdir -p lns/physics/LNS_systems
touch lns/physics/LNS_systems/__init__.py
touch lns/physics/LNS_systems/base_system.py
touch lns/physics/LNS_systems/lns_1d_visc_heat.py

# Numerics components
mkdir -p lns/numerics
touch lns/numerics/__init__.py
touch lns/numerics/fluxes.py
touch lns/numerics/reconstruction.py
touch lns/numerics/limiters.py
touch lns/numerics/time_integration.py

# Solver component
mkdir -p lns/solver
touch lns/solver/__init__.py
touch lns/solver/fvm_solver.py

# Post-processing components
mkdir -p lns/post_processing
touch lns/post_processing/__init__.py
touch lns/post_processing/analysis.py
touch lns/post_processing/plotting.py

# Tests directory
mkdir -p tests
touch tests/__init__.py

# Unit tests
mkdir -p tests/unit
touch tests/unit/__init__.py
touch tests/unit/test_state.py
touch tests/unit/test_eos.py
touch tests/unit/test_fluxes.py

# Validation tests
mkdir -p tests/validation
touch tests/validation/__init__.py
touch tests/validation/test_advection.py
touch tests/validation/test_sod_shock_tube.py
touch tests/validation/test_ns_limit.py

# Examples directory
mkdir -p examples
# We will create notebooks here later, so no need for empty files.

# Project root files
touch setup.py
touch README.md

echo "Project structure for 'LNS-solver' created successfully."

# List the created structure
find . -print | sed -e 's;[^/]*/;|____;g;s;____|; |;g'

cd ..