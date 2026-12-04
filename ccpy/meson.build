py3.install_sources(['__init__.py', '_version.py'], subdir: 'ccpy')

# PySCF/FCIDUMP supplies the molecular Hamiltonian; no native AO integrals,
# SCF, DFT, gradients, geometry optimization, or object-oriented SCF API.
subdir('cc')
subdir('cholesky')
subdir('constants')
subdir('drivers')
subdir('energy')
subdir('hbar')
subdir('interfaces')
subdir('left')
subdir('lib')
subdir('models')
subdir('utilities')

# Driver imports these registries at module load time. Do not install the
# corresponding EOM/LR implementations in the FDRS-only distribution.
foreach pkg : ['eomcc', 'eom_guess', 'lrcc']
  py3.install_sources(pkg / '__init__.py', subdir: 'ccpy' / pkg)
endforeach
