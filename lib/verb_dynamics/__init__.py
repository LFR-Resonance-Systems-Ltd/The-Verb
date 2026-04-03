"""
verb-dynamics — Dynamical systems library for The Verb framework.
动词动力学——《动词》框架的动力系统库
"""

from .attractors import (
    lorenz,
    rossler,
    limit_cycle,
    fixed_point_system,
    classify,
    AttractorType,
)
from .resonance import couple, constraint_spectrum_overlap, ResonanceCoupling
from .flow_field import perlin_field, density_gradient, FlowField
from .rhythm import detect_periods, self_return_time, RhythmAnalysis
from .nesting import NestingLayer, build_hierarchy

__version__ = "0.1.0"
__all__ = [
    "lorenz", "rossler", "limit_cycle", "fixed_point_system", "classify", "AttractorType",
    "couple", "constraint_spectrum_overlap", "ResonanceCoupling",
    "perlin_field", "density_gradient", "FlowField",
    "detect_periods", "self_return_time", "RhythmAnalysis",
    "NestingLayer", "build_hierarchy",
]
