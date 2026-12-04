# CCpy: FDRS-only build

This fork builds the ground-state coupled-cluster backend for FDRS.
Use PySCF for mean-field calculations and molecular integrals. The retained
solver entry point is `ccpy.Driver.from_pyscf`; CCSD, CCSDT, CCSDTQ,
CCSDT(P) and CCSDTQ(P) (including the existing selected Cholesky variants)
are the intended methods. Full high-rank calculations are retained for
small-system verification. The upstream solver equations and Fortran
kernels are unchanged.

Native Libint2/Eigen/nanobind AO integrals, native SCF/DFT, gradients,
optimization, EOM/LR, and the new native-SCF object-oriented API are
not part of the installed backend. Original sources remain in the fork.
The legacy Driver class still contains methods for features outside this
build; their presence does not imply support. GAMESS parsing is optional.

## Install (Linux, LP64 BLAS/LAPACK)

Install a C compiler, GFortran (with OpenMP), pkg-config, and a working
BLAS/LAPACK development library. OpenBLAS is preferred, but the ordinary
system BLAS and LAPACK are sufficient:

    sudo apt install gcc gfortran pkg-config libblas-dev liblapack-dev

In a Pixi/conda-forge environment, the compiler and `libblas`, `liblapack`
with an LP64 implementation may instead come from the environment.

    uv pip install 'coupled-cluster-py[pyscf] @ git+https://github.com/RTChou67/ccpy.git'

For a local checkout and explicit system library selection:

    uv pip install '.[pyscf]' --config-setting=setup-args=-Dblas=blas --config-setting=setup-args=-Dlapack=lapack

No Libint2, Eigen3, C++ compiler, or nanobind is required by this build.
BLAS/LAPACK are still linked by the Fortran extension. Do not link an
ILP64 provider against the existing default-integer Fortran kernels.

## Validation after building

    uv pip install pytest
    python -m pytest tests/test_fdrs_minimal.py -q

This test exercises CCSD, CCSDT, CCSDTQ and full/partial P spaces through
the PySCF interface, including empty spin blocks. The fork has not yet
been built end to end in the development sandbox.
