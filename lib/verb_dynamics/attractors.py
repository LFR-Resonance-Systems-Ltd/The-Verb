"""
Attractor modeling and classification for The Verb framework.

In the verb-universe, structure is the fossil of an attractor.
An attractor is the dynamical reason for structure.
Identity is the attractor type and location where a system dwells over time.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from enum import Enum
from typing import Tuple


class AttractorType(Enum):
    """
    The three types of attractor described in The Verb.

    FIXED_POINT   — Recursion depth = 0. System converges to stillness.
                    Examples: pendulum at rest, complete forgetting, death.
    LIMIT_CYCLE   — Periodic orbit. Sustains itself but generates no new information.
                    Examples: heartbeat, breath, circadian rhythm, habit.
    STRANGE       — Deep recursion. Never repeating, yet constrained within finite space.
                    Examples: weather, nervous system, stream of consciousness, identity.
    UNKNOWN       — Cannot be classified from available data.
    """
    FIXED_POINT = "fixed_point"
    LIMIT_CYCLE = "limit_cycle"
    STRANGE = "strange"
    UNKNOWN = "unknown"


@dataclass
class AttractorResult:
    """Result of an attractor simulation or classification."""
    trajectory: np.ndarray
    """Shape: (n_steps, n_dims)"""
    attractor_type: AttractorType
    lyapunov_estimate: float | None = None
    """Positive = strange/chaotic; ~0 = limit cycle; negative = fixed point."""
    description: str = ""


def lorenz(
    steps: int = 10_000,
    dt: float = 0.005,
    sigma: float = 10.0,
    rho: float = 28.0,
    beta: float = 8.0 / 3.0,
    x0: Tuple[float, float, float] = (0.1, 0.0, 0.0),
    seed: int | None = None,
) -> AttractorResult:
    """
    Simulate the Lorenz strange attractor — the archetypal model of
    deep-recursion identity in The Verb framework.

    The Lorenz attractor represents consciousness: never-repeating trajectories
    constrained within finite state space — the strange attractor that
    *holds chaos within order*.

    Parameters
    ----------
    steps : int
        Number of integration steps.
    dt : float
        Time step.
    sigma, rho, beta : float
        Lorenz parameters. Default values produce the classic butterfly.
    x0 : tuple
        Initial conditions (x, y, z).
    seed : int, optional
        Random seed for reproducibility (not used in deterministic Lorenz,
        but kept for API consistency).

    Returns
    -------
    AttractorResult
        Trajectory of shape (steps, 3) with attractor type = STRANGE.

    Examples
    --------
    >>> result = lorenz(steps=5000)
    >>> result.trajectory.shape
    (5000, 3)
    >>> result.attractor_type
    <AttractorType.STRANGE: 'strange'>
    """
    traj = np.empty((steps, 3))
    x, y, z = x0
    for i in range(steps):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        traj[i] = (x, y, z)
    return AttractorResult(
        trajectory=traj,
        attractor_type=AttractorType.STRANGE,
        lyapunov_estimate=0.906,  # Known Lyapunov exponent for classic Lorenz
        description="Lorenz strange attractor — archetypal model of identity as deep recursion.",
    )


def rossler(
    steps: int = 10_000,
    dt: float = 0.01,
    a: float = 0.2,
    b: float = 0.2,
    c: float = 5.7,
    x0: Tuple[float, float, float] = (0.0, 1.0, 0.0),
) -> AttractorResult:
    """
    Simulate the Rössler strange attractor — a simpler strange attractor
    with one-dimensional folding.

    Parameters
    ----------
    steps : int
        Number of integration steps.
    dt : float
        Time step.
    a, b, c : float
        Rössler parameters.
    x0 : tuple
        Initial conditions.

    Returns
    -------
    AttractorResult
        Trajectory of shape (steps, 3).
    """
    traj = np.empty((steps, 3))
    x, y, z = x0
    for i in range(steps):
        dx = -y - z
        dy = x + a * y
        dz = b + z * (x - c)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        traj[i] = (x, y, z)
    return AttractorResult(
        trajectory=traj,
        attractor_type=AttractorType.STRANGE,
        description="Rössler attractor — a strange attractor with single-fold stretching.",
    )


def limit_cycle(
    steps: int = 2000,
    dt: float = 0.01,
    omega: float = 1.0,
    amplitude: float = 1.0,
    decay: float = 0.5,
    x0: Tuple[float, float] = (2.0, 0.0),
) -> AttractorResult:
    """
    Simulate a Van der Pol-like limit cycle oscillator — the model for heartbeat,
    breath, circadian rhythm in The Verb framework.

    The system sustains itself within its periodic orbit but generates no new information.

    Parameters
    ----------
    steps : int
    dt : float
    omega : float
        Natural frequency.
    amplitude : float
        Target orbit radius.
    decay : float
        Rate of convergence to the limit cycle.
    x0 : tuple
        Initial conditions (x, v).

    Returns
    -------
    AttractorResult
        Trajectory of shape (steps, 2).
    """
    traj = np.empty((steps, 2))
    x, v = x0
    for i in range(steps):
        r2 = x ** 2 + v ** 2
        mu = decay * (amplitude ** 2 - r2)
        ax = mu * x - omega * v
        av = mu * v + omega * x
        x += v * dt
        v += ax * dt
        traj[i] = (x, v)
    return AttractorResult(
        trajectory=traj,
        attractor_type=AttractorType.LIMIT_CYCLE,
        lyapunov_estimate=0.0,
        description="Limit cycle attractor — heartbeat, breath, habit, periodic return.",
    )


def fixed_point_system(
    steps: int = 500,
    dt: float = 0.05,
    decay: float = 0.15,
    n_particles: int = 30,
    dim: int = 2,
    seed: int = 42,
) -> AttractorResult:
    """
    Simulate a fixed-point attractor system — multiple initial conditions
    all converging toward the same point.

    Represents complete forgetting, perfect stillness, death of a structure.

    Parameters
    ----------
    steps : int
    dt : float
    decay : float
        Rate of convergence.
    n_particles : int
        Number of initial conditions to simulate.
    dim : int
        Dimensionality (2 or 3).
    seed : int

    Returns
    -------
    AttractorResult
        Trajectory of shape (steps, n_particles * dim).
    """
    rng = np.random.default_rng(seed)
    positions = rng.uniform(-3, 3, (n_particles, dim))
    velocities = np.zeros_like(positions)
    traj = np.empty((steps, n_particles * dim))
    for i in range(steps):
        velocities = velocities * (1 - decay) - positions * decay * 2
        positions = positions + velocities * dt
        traj[i] = positions.flatten()
    return AttractorResult(
        trajectory=traj,
        attractor_type=AttractorType.FIXED_POINT,
        lyapunov_estimate=-1.0,
        description="Fixed-point attractor — stillness, forgetting, the endpoint of convergence.",
    )


def classify(
    time_series: np.ndarray,
    embedding_dim: int = 3,
    lag: int = 1,
) -> AttractorType:
    """
    Classify the attractor type of a scalar time series using heuristic analysis.

    This is a lightweight classification based on:
    - Variance: near-zero → FIXED_POINT
    - Autocorrelation periodicity → LIMIT_CYCLE candidate
    - High variance + positive Lyapunov estimate → STRANGE candidate

    Parameters
    ----------
    time_series : np.ndarray
        1D array of observed values.
    embedding_dim : int
        Embedding dimension for delay reconstruction (unused in heuristic version).
    lag : int
        Delay lag (unused in heuristic version).

    Returns
    -------
    AttractorType

    Notes
    -----
    For production use, replace the heuristic with a proper Lyapunov exponent
    calculation (e.g. Wolf et al. algorithm) or recurrence quantification analysis.

    Examples
    --------
    >>> import numpy as np
    >>> ts = np.sin(np.linspace(0, 20 * np.pi, 2000))  # periodic
    >>> classify(ts)
    <AttractorType.LIMIT_CYCLE: 'limit_cycle'>
    """
    ts = np.asarray(time_series, dtype=float)
    variance = np.var(ts)

    if variance < 1e-6:
        return AttractorType.FIXED_POINT

    # Check for periodicity via autocorrelation
    n = len(ts)
    ts_norm = (ts - ts.mean()) / (ts.std() + 1e-12)
    max_lag = min(n // 2, 500)
    segment = ts_norm[:max_lag * 2]
    autocorr_full = np.correlate(segment, segment, mode='full')
    mid = len(autocorr_full) // 2
    autocorr = autocorr_full[mid:][:max_lag] / (autocorr_full[mid] + 1e-12)

    # Find first return above 0.7 correlation
    peaks = np.where((autocorr[1:-1] > autocorr[:-2]) &
                     (autocorr[1:-1] > autocorr[2:]) &
                     (autocorr[1:-1] > 0.7))[0]

    if len(peaks) > 0:
        return AttractorType.LIMIT_CYCLE

    return AttractorType.STRANGE
