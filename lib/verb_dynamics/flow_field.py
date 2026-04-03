"""
Flow field computation and density gradient analysis.

Space is not an empty container. It is the relatively low-density background
field of flow itself — the medium, not yet strongly structured.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from typing import Tuple, Optional


@dataclass
class FlowField:
    """
    A 2D flow field: each cell contains a velocity vector (vx, vy).

    The field represents the background flow at a given instant —
    the medium through which structures propagate and interact.
    """
    vx: np.ndarray
    """Horizontal velocity component. Shape: (height, width)."""
    vy: np.ndarray
    """Vertical velocity component. Shape: (height, width)."""
    density: np.ndarray
    """Local flow density (interference intensity). Shape: (height, width)."""

    @property
    def shape(self) -> Tuple[int, int]:
        return self.vx.shape

    def magnitude(self) -> np.ndarray:
        """Return speed (magnitude of velocity) at each cell."""
        return np.sqrt(self.vx ** 2 + self.vy ** 2)

    def curl(self) -> np.ndarray:
        """
        Compute the curl (rotation) of the flow field.

        High curl regions indicate vortex formation — the seed of structure.
        """
        dvx_dy = np.gradient(self.vx, axis=0)
        dvy_dx = np.gradient(self.vy, axis=1)
        return dvy_dx - dvx_dy

    def divergence(self) -> np.ndarray:
        """
        Compute the divergence of the flow field.

        Negative divergence indicates convergence — the tendency toward gravity.
        """
        dvx_dx = np.gradient(self.vx, axis=1)
        dvy_dy = np.gradient(self.vy, axis=0)
        return dvx_dx + dvy_dy


def perlin_field(
    width: int = 100,
    height: int = 100,
    scale: float = 0.05,
    octaves: int = 4,
    persistence: float = 0.5,
    lacunarity: float = 2.0,
    seed: int = 42,
    time: float = 0.0,
) -> FlowField:
    """
    Generate a flow field driven by Perlin-like noise.

    Approximates the undirected, continuous flow of the verb-universe's background.
    Uses layered sinusoidal noise as a Perlin approximation (no external dependencies).

    Parameters
    ----------
    width, height : int
        Dimensions of the field.
    scale : float
        Spatial frequency of the base noise.
    octaves : int
        Number of noise layers. More octaves = more detail.
    persistence : float
        Amplitude multiplier per octave.
    lacunarity : float
        Frequency multiplier per octave.
    seed : int
    time : float
        Time parameter for animation (shifts the noise).

    Returns
    -------
    FlowField

    Examples
    --------
    >>> field = perlin_field(50, 50, scale=0.05)
    >>> field.shape
    (50, 50)
    >>> field.curl().max() > 0
    True
    """
    rng = np.random.default_rng(seed)

    xs = np.linspace(0, width * scale, width)
    ys = np.linspace(0, height * scale, height)
    xgrid, ygrid = np.meshgrid(xs, ys)

    noise = np.zeros((height, width))
    amp = 1.0
    freq = 1.0
    for _ in range(octaves):
        # Random phase offsets per octave
        px = rng.uniform(0, 100)
        py = rng.uniform(0, 100)
        pt = rng.uniform(0, 100)
        noise += amp * np.sin(
            xgrid * freq + px + time * 0.1
        ) * np.cos(
            ygrid * freq + py + time * 0.07
        ) * np.sin(
            (xgrid + ygrid) * freq * 0.5 + pt
        )
        amp *= persistence
        freq *= lacunarity

    # Convert noise scalar field to flow angles
    angle = noise * np.pi * 2

    vx = np.cos(angle)
    vy = np.sin(angle)

    # Density from divergence magnitude (simplified)
    dvx_dx = np.gradient(vx, axis=1)
    dvy_dy = np.gradient(vy, axis=0)
    density = np.abs(dvx_dx + dvy_dy)
    density = density / (density.max() + 1e-12)

    return FlowField(vx=vx, vy=vy, density=density)


def density_gradient(
    density_field: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute the gradient of a density field.

    In the verb-universe, gravity arises as the dynamical tendency of flow
    to converge from lower-density regions toward higher-density regions.
    The density gradient is the mechanism of this tendency.

    Parameters
    ----------
    density_field : np.ndarray
        2D array of density values. Shape: (height, width).

    Returns
    -------
    (grad_x, grad_y) : Tuple[np.ndarray, np.ndarray]
        Gradient components pointing toward increasing density.

    Examples
    --------
    >>> import numpy as np
    >>> d = np.zeros((10, 10))
    >>> d[5, 5] = 1.0  # Point mass
    >>> gx, gy = density_gradient(d)
    >>> gx.shape
    (10, 10)
    """
    grad_y, grad_x = np.gradient(density_field)
    return grad_x, grad_y


def gravity_field(
    density_field: np.ndarray,
    softening: float = 0.5,
) -> FlowField:
    """
    Compute a gravitational flow field from a density distribution.

    Gravity is the convergence tendency produced by the density gradient —
    the organizing influence that material structures exert on background flow.

    Parameters
    ----------
    density_field : np.ndarray
        2D array of density values. Shape: (height, width).
    softening : float
        Softening length to avoid singularities at density peaks.

    Returns
    -------
    FlowField
        A flow field where vectors point toward high-density regions.
    """
    h, w = density_field.shape
    ys, xs = np.mgrid[0:h, 0:w]
    gx = np.zeros((h, w))
    gy = np.zeros((h, w))

    # For efficiency, use gradient of density as proxy
    dgy, dgx = np.gradient(density_field)

    # Flow converges toward gradient (toward higher density)
    mag = np.sqrt(dgx ** 2 + dgy ** 2) + softening
    gx = dgx / mag
    gy = dgy / mag

    return FlowField(vx=gx, vy=gy, density=density_field)
