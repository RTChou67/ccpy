"""Access the optional native AO integral extension without hiding load errors."""
from functools import lru_cache
from importlib import import_module
from importlib.util import find_spec

HAS_LIBINT = find_spec("ccpy.integrals._libint") is not None


@lru_cache(maxsize=1)
def require_libint():
    """Return the extension, or explain how to enable the native backend."""
    if not HAS_LIBINT:
        raise ImportError(
            "CCpy's native AO integral backend is not installed. "
            "Rebuild with -Denable_libint=true and Libint2/Eigen3, "
            "or use Driver.from_pyscf / Driver.from_fcidump for post-HF calculations."
        )
    # A present but broken extension must not be mistaken for a disabled one.
    return import_module("ccpy.integrals._libint")
