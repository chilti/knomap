"""
KnoMap Engine package entrypoint.
Exposes SOM, UMAP, hardware detection, and semantic manifold tools cleanly
when installed in editable mode (pip install -e ../knomap).
"""
import os
import sys

_ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
_LIB_DIR = os.path.join(_ENGINE_DIR, "lib")

for _path in (_ENGINE_DIR, _LIB_DIR):
    if os.path.isdir(_path) and _path not in sys.path:
        sys.path.insert(0, _path)

from .hardware_detector import detect_hardware  # noqa: E402
from .som_solver import (  # noqa: E402
    SOMSolver,
    run_umap,
    recommend_training_epochs,
    compute_weight_drift,
)
from . import main_engine  # noqa: E402
from . import semantic_engine  # noqa: E402

__all__ = [
    "detect_hardware",
    "SOMSolver",
    "run_umap",
    "recommend_training_epochs",
    "compute_weight_drift",
    "main_engine",
    "semantic_engine",
]
