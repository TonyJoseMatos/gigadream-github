"""
GIGADREAM // GITHUB PORTAL
Live GitHub profile transmission by Tony Jose Matos (@TonyJMatos)
"""

__version__ = "0.1.0"
__author__ = "Tony Jose Matos"

from .cli import main
from .art import MODES, build_frames, render_frame
from .github_api import fetch_profile

__all__ = ["main", "MODES", "build_frames", "render_frame", "fetch_profile"]