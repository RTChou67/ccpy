"""Smoke test for the PySCF ground-state backend (with or without native AO integrals)."""
import itertools
import numpy as np
from pyscf import gto, scf, lib
from ccpy import Driver


def full_space(system, rank):
    no = (system.noccupied_alpha, system.noccupied_beta)
    nv = (system.nunoccupied_alpha, system.nunoccupied_beta)
    out = {}
    for na in range(rank, -1, -1):
        nb = rank - na
        spin = 'a' * na + 'b' * nb
        rows = [a + b + i + j for a, b, i, j in itertools.product(
            itertools.combinations(range(1, nv[0] + 1), na),
            itertools.combinations(range(1, nv[1] + 1), nb),
            itertools.combinations(range(1, no[0] + 1), na),
            itertools.combinations(range(1, no[1] + 1), nb))]
        out[spin] = np.array(rows or [[1] * (2 * rank)], dtype=np.int32, order='F')
    return out


def test_selected_cc():
    lib.num_threads(1)
    mol = gto.M(atom='H 0 0 0; H 0 0 1.4; H 0 0 2.8; H 0 0 4.2',
                basis='sto-3g', symmetry='C1', verbose=0)
    mf = scf.RHF(mol).run(conv_tol=1e-12)
    assert mf.converged

    def fresh():
        d = Driver.from_pyscf(mf, nfrozen=0)
        d.options.update(RHF_symmetry=False, energy_convergence=1e-10,
                         amp_convergence=1e-8, maximum_iterations=150)
        return d

    energies = {}
    for method in ('ccsd', 'ccsdt', 'ccsdtq'):
        d = fresh()
        d.run_cc(method)
        energies[method] = d.correlation_energy
        assert np.isfinite(energies[method])
    d = fresh()
    d.run_ccp('ccsdt_p', t3_excitations=full_space(d.system, 3))
    assert abs(d.correlation_energy - energies['ccsdt']) < 1e-8

    d = fresh()
    d.run_ccp('ccsdtq_p', t3_excitations=full_space(d.system, 3),
              t4_excitations=full_space(d.system, 4))
    assert abs(d.correlation_energy - energies['ccsdtq']) < 1e-8

    d = fresh()
    t4 = {s: np.ones((1, 8), dtype=np.int32, order='F')
          for s in full_space(d.system, 4)}
    d.run_ccp('ccsdtq_p', t3_excitations=full_space(d.system, 3),
              t4_excitations=t4)
    assert abs(d.correlation_energy - energies['ccsdt']) < 1e-8
