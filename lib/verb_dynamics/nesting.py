"""
Nested structure emergence modeling for The Verb framework.

Nesting is flow's strategy for exploring infinite possibility through
layer upon layer of local constraint. Each layer takes the existence of
the layer below as its foundation, and holds the meaning of the layer
above as its possibility.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field
from typing import List, Optional, Callable


@dataclass
class NestingLayer:
    """
    Represents a single layer in a nested hierarchy.

    Each layer is a standing wave pattern that has become stable enough
    to serve as the background flow for the next layer.

    Parameters
    ----------
    name : str
        Human-readable name for this layer.
    scale : float
        Characteristic scale (e.g., length in meters, frequency in Hz).
    density : float
        Structural density of this layer [0, 1]. Higher = more structured.
    is_closed : bool
        Whether this layer forms a closed loop (determines if it can
        serve as background for a higher layer).
    parent : NestingLayer | None
        The layer this one is built upon.
    children : list
        Layers that are built on top of this one.
    """
    name: str
    scale: float
    density: float = 0.5
    is_closed: bool = True
    parent: Optional["NestingLayer"] = field(default=None, repr=False)
    children: List["NestingLayer"] = field(default_factory=list, repr=False)
    metadata: dict = field(default_factory=dict, repr=False)

    def add_child(self, child: "NestingLayer") -> "NestingLayer":
        """
        Add a higher-level layer built upon this one.

        The paradox of nesting: closure creates openness at a higher dimension.
        Each layer's closure is not an endpoint — it is the means by which
        a richer openness becomes possible.
        """
        child.parent = self
        self.children.append(child)
        return child

    @property
    def depth(self) -> int:
        """How many layers deep this layer is (0 = root)."""
        if self.parent is None:
            return 0
        return self.parent.depth + 1

    @property
    def root(self) -> "NestingLayer":
        """Find the base (flow) layer of the hierarchy."""
        if self.parent is None:
            return self
        return self.parent.root

    def all_layers(self) -> List["NestingLayer"]:
        """Return this layer and all descendants, depth-first."""
        result = [self]
        for child in self.children:
            result.extend(child.all_layers())
        return result

    def effective_density(self) -> float:
        """
        Compute the effective density: accumulated through all parent layers.

        The solidity of each layer is the dynamic equilibrium that the
        softness of the layer beneath it reaches at a faster scale.
        """
        if self.parent is None:
            return self.density
        return self.density * (1 + self.parent.effective_density() * 0.5)

    def __repr__(self) -> str:
        indent = "  " * self.depth
        return f"{indent}NestingLayer({self.name!r}, scale={self.scale:.2e}, density={self.density:.2f})"


def build_hierarchy(layers: Optional[List[dict]] = None) -> NestingLayer:
    """
    Build a predefined nesting hierarchy illustrating the verb-universe's
    scales of structure.

    If no layers are provided, builds the canonical hierarchy from The Verb:
    quantum flow → atoms → molecules → cells → organisms → consciousness → culture.

    Parameters
    ----------
    layers : list of dict, optional
        Custom layers. Each dict should have keys: name, scale, density, is_closed.
        They will be nested in order (first = root/background flow).

    Returns
    -------
    NestingLayer
        The root (background flow) layer of the hierarchy.

    Examples
    --------
    >>> root = build_hierarchy()
    >>> root.name
    'Background Flow'
    >>> len(root.all_layers())
    8
    """
    if layers is None:
        layers = [
            {"name": "Background Flow", "scale": 1e-35, "density": 0.01, "is_closed": False},
            {"name": "Quantum Field", "scale": 1e-18, "density": 0.15, "is_closed": True},
            {"name": "Atomic Structure", "scale": 1e-10, "density": 0.45, "is_closed": True},
            {"name": "Molecular Bond", "scale": 1e-9, "density": 0.55, "is_closed": True},
            {"name": "Cell", "scale": 1e-5, "density": 0.70, "is_closed": True},
            {"name": "Neural Network", "scale": 1e-3, "density": 0.80, "is_closed": True},
            {"name": "Consciousness", "scale": 1e0, "density": 0.90, "is_closed": True},
            {"name": "Culture / Symbol", "scale": 1e3, "density": 0.50, "is_closed": False},
        ]

    if not layers:
        raise ValueError("At least one layer required.")

    root = NestingLayer(**layers[0])
    current = root
    for layer_data in layers[1:]:
        new_layer = NestingLayer(**layer_data)
        current.add_child(new_layer)
        current = new_layer

    return root


def print_hierarchy(root: NestingLayer) -> str:
    """
    Print a text-art representation of the nesting hierarchy.

    Parameters
    ----------
    root : NestingLayer

    Returns
    -------
    str
        Multi-line string representation.
    """
    lines = []
    for layer in root.all_layers():
        indent = "  " * layer.depth
        arrow = "└─ " if layer.depth > 0 else ""
        closed = "⊂" if layer.is_closed else "~"
        lines.append(
            f"{indent}{arrow}{closed} {layer.name}  "
            f"(scale: {layer.scale:.2e}, density: {layer.density:.2f}, "
            f"depth: {layer.depth})"
        )
    return "\n".join(lines)
