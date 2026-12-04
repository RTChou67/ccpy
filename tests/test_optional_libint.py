"""Regression checks for the optional AO backend and restored post-HF modules."""
import importlib
import importlib.util

import pytest

import ccpy
from ccpy.integrals import HAS_LIBINT
from ccpy.lib import core


def test_complete_post_hf_surface():
    from ccpy import AdaptDriver, AdaptiveCCPQ, CCP3, CCP4, CCSDT_P, CCSDTQ_P, Driver
    assert callable(Driver.from_pyscf)
    assert all(callable(x) for x in (AdaptDriver, AdaptiveCCPQ, CCP3, CCP4, CCSDT_P, CCSDTQ_P))
    for module in (
        "ccpy.cc.ccsdt_p", "ccpy.cc.ccsdt_p_chol", "ccpy.cc.ccsdtq_p",
        "ccpy.cc.ccsdtq_p_chol", "ccpy.drivers.adaptive",
        "ccpy.methods.ccpq", "ccpy.methods.corrections", "ccpy.moments.ccp3",
        "ccpy.moments.ccp34", "ccpy.moments.ccp3_chol",
        "ccpy.left.left_ccsdt_p", "ccpy.hbar.hbar_ccsdt_p",
        "ccpy.eomcc.eomccsdt_p", "ccpy.gradients", "ccpy.optimize",
        "ccpy.integrals.basis", "ccpy.integrals.integrals", "ccpy.scf",
    ):
        importlib.import_module(module)
    for name in (
        "cc_loops2", "ccsdt_p_loops", "ccsdt_p_chol_loops",
        "ccsdtq_p_loops", "ccp3_adaptive_loops", "ccp34_adaptive_loops",
        "ccp3_full_correction", "eomccsdt_p_loops", "leftccsdt_p_loops",
    ):
        assert hasattr(core, name), name


def test_optional_backend():
    from ccpy.integrals import integrals
    from ccpy.integrals.basis import build_basis_from_dict
    assert HAS_LIBINT == (importlib.util.find_spec("ccpy.integrals._libint") is not None)
    if HAS_LIBINT:
        from ccpy.integrals import Basis, Shell
        mol = ccpy.Molecule("H 0 0 0; H 0 0 0.74", "sto-3g", cholesky_tei=True, verbose=False)
        assert integrals.overlap(mol).shape == (2, 2)
        assert Basis is not None and Shell is not None
    else:
        with pytest.raises(ImportError, match="enable_libint=true"):
            ccpy.Molecule("H 0 0 0; H 0 0 0.74", "sto-3g", verbose=False)
        with pytest.raises(ImportError, match="enable_libint=true"):
            _ = integrals.LIBINT2_MAX_AM
        with pytest.raises(ImportError, match="enable_libint=true"):
            from ccpy.integrals import Basis
        with pytest.raises(ImportError, match="enable_libint=true"):
            build_basis_from_dict({"schema_version": 1, "nshells": 0, "shells": []})
