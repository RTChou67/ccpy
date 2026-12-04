# CCpy with optional native AO integrals

This fork retains the upstream CCpy Python modules, method registries and complete
Fortran kernels. The only optional compiled extension is `ccpy.integrals._libint`.
The default build (`-Denable_libint=true`) retains native SCF/DFT, AO integrals and
native-reference gradients, just as upstream. The disabled build still installs
the Python modules for those features, but operations requiring the absent AO
backend report an explicit ImportError. It does not substitute another integral
engine for native SCF or analytic gradients.

For FDRS, use external PySCF integrals via `Driver.from_pyscf` (or FCIDUMP).
CCSDT(P), CCSDTQ(P), Cholesky variants, adaptive CC(P;Q), moment corrections,
left-CC, EOM, LR and other post-HF modules remain in the build.

## Build

Use a C compiler, GFortran with OpenMP, and LP64 BLAS/LAPACK.
For example, from a checkout:

    python -m pip install '.[pyscf]' --config-settings=setup-args=-Denable_libint=false

or

    uv pip install 'coupled-cluster-py[pyscf] @ git+https://github.com/RTChou67/ccpy.git' -Csetup-args=-Denable_libint=false

No Libint2, Eigen3 or C++ compiler is needed when disabled. Nanobind remains a
PEP 517 build dependency for the default full build, but is not compiled in the
disabled build. Enable Libint explicitly with `-Denable_libint=true` and provide
the required SDK. Standard LP64 system BLAS/LAPACK remain supported as before.

The `fdrs-no-libint` branch differs only in the default value of
`enable_libint`, allowing a direct Git dependency in Pixi without needing to
pass PEP 517 config settings.

## Tests

From outside the source checkout (to import the installed wheel):

    python -m pytest --import-mode=importlib /path/to/ccpy/tests/test_optional_libint.py /path/to/ccpy/tests/test_fdrs_minimal.py -q

The first test checks the post-HF module surface and optional backend;
the second exercises full and selected CC energies via PySCF. For additional
numerical checks of the restored adaptive selection and moment corrections:

    python -m pytest --import-mode=importlib /path/to/ccpy/tests/f2/test_adaptive_f2.py::test_adaptive_f2 /path/to/ccpy/tests/f2/test_adaptive_chol_f2.py::test_adaptive_f2 -q

Run the complete upstream suite for the enabled build. Native AO-dependent
tests require the enabled build. Full compilation and numerical regression are
required before using either build for production results.
