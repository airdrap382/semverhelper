"""SemverHelper: Handles version bumps, changelog updates and tags so releases stay consistent."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]