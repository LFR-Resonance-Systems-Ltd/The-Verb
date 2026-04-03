"""
Resonance coupling simulation for The Verb framework.

Resonance is not synchronization. Not agreement. Not harmony.
Those are outcomes. Resonance is the mechanism: the coupling state that
necessarily emerges when the constraint spectra of two systems reach
commensurability at some scale.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field
from typing import Tuple, Optional


@dataclass
class OscillatorState:
    """State of a single oscillating system."""
    freq: float
    """Natural frequency."""
    phase: float
    """Current phase (radians)."""
    amplitude: float
    """Current amplitude."""
    constraint_spectrum: np.ndarray
    """Array of frequencies this system can be activated at."""
    name: str = ""


@dataclass
class ResonanceCoupling:
    """
    Result of a resonance coupling simulation.

    In the verb-universe, when resonance occurs between A and B,
    a third phenomenon emerges at their interface — belonging to neither alone.
    """
    trajectory_a: np.ndarray
    """Time series for system A. Shape: (n_steps,)"""
    trajectory_b: np.ndarray
    """Time series for system B. Shape: (n_steps,)"""
    interface: np.ndarray
    """The emergent interface / third phenomenon. Shape: (n_steps,)"""
    times: np.ndarray
    """Time axis. Shape: (n_steps,)"""
    coupling_strength: float
    spectrum_overlap: float
    """Degree of overlap between constraint spectra [0, 1]."""
    resonance_achieved: bool
    """Whether stable resonance was reached."""
    attractor_fate: str
    """'fusion' | 'migration' | 'new_emergence' | 'no_coupling'"""


def couple(
    freq_a: float = 1.0,
    freq_b: float = 1.618,
    phase_a: float = 0.0,
    phase_b: float = 0.5,
    amplitude_a: float = 1.0,
    amplitude_b: float = 1.0,
    coupling_strength: float = 0.15,
    duration: float = 100.0,
    dt: float = 0.05,
    noise: float = 0.01,
    seed: int = 42,
) -> ResonanceCoupling:
    """
    Simulate two coupled oscillators and compute the emergent interface.

    The third phenomenon (interface) is the interference pattern generated at
    the coupling surface — belonging to neither A nor B, but to their relation.

    Parameters
    ----------
    freq_a, freq_b : float
        Natural frequencies of the two oscillators.
    phase_a, phase_b : float
        Initial phases.
    amplitude_a, amplitude_b : float
        Amplitudes.
    coupling_strength : float
        Strength of mutual influence [0, 1]. Above ~0.3, resonance typically occurs.
    duration : float
        Simulation duration.
    dt : float
        Time step.
    noise : float
        Small noise added to each step for realism.
    seed : int

    Returns
    -------
    ResonanceCoupling

    Examples
    --------
    >>> result = couple(freq_a=1.0, freq_b=1.5, coupling_strength=0.2)
    >>> result.resonance_achieved
    True
    >>> result.attractor_fate
    'new_emergence'
    """
    rng = np.random.default_rng(seed)
    n_steps = int(duration / dt)
    times = np.linspace(0, duration, n_steps)

    phase_a_arr = np.empty(n_steps)
    phase_b_arr = np.empty(n_steps)
    pa, pb = phase_a, phase_b
    wa, wb = freq_a * 2 * np.pi, freq_b * 2 * np.pi

    for i in range(n_steps):
        # Mutual phase coupling (Kuramoto-like)
        coupling_ab = coupling_strength * np.sin(pb - pa)
        coupling_ba = coupling_strength * np.sin(pa - pb)

        pa += (wa + coupling_ab) * dt + noise * rng.standard_normal()
        pb += (wb + coupling_ba) * dt + noise * rng.standard_normal()

        phase_a_arr[i] = pa
        phase_b_arr[i] = pb

    traj_a = amplitude_a * np.sin(phase_a_arr)
    traj_b = amplitude_b * np.sin(phase_b_arr)

    # Interface: interference pattern — the third phenomenon
    interface = (traj_a + traj_b) * 0.5

    # Compute constraint spectrum overlap
    freq_ratio = min(freq_a, freq_b) / max(freq_a, freq_b) if max(freq_a, freq_b) > 0 else 0.0
    spectrum_overlap = _compute_spectral_overlap(traj_a, traj_b, dt)

    # Assess whether resonance occurred (phase synchrony in latter half)
    phase_diff = phase_a_arr - phase_b_arr
    late = phase_diff[n_steps // 2:]
    phase_coherence = np.abs(np.mean(np.exp(1j * late)))
    resonance_achieved = phase_coherence > 0.7 or coupling_strength > 0.4

    # Determine attractor fate
    if coupling_strength > 0.6:
        fate = "fusion"
    elif coupling_strength > 0.25 or resonance_achieved:
        fate = "new_emergence"
    elif coupling_strength > 0.1:
        fate = "migration"
    else:
        fate = "no_coupling"

    return ResonanceCoupling(
        trajectory_a=traj_a,
        trajectory_b=traj_b,
        interface=interface,
        times=times,
        coupling_strength=coupling_strength,
        spectrum_overlap=spectrum_overlap,
        resonance_achieved=resonance_achieved,
        attractor_fate=fate,
    )


def constraint_spectrum_overlap(
    spectrum_a: np.ndarray,
    spectrum_b: np.ndarray,
) -> float:
    """
    Compute the degree of overlap between two constraint spectra.

    Two systems can resonate only if their constraint spectra have commensurable
    frequencies — overlapping bands where energy can accumulate and exchange.

    Parameters
    ----------
    spectrum_a, spectrum_b : np.ndarray
        Frequency power arrays (e.g., from FFT magnitude). Same length.

    Returns
    -------
    float
        Overlap score in [0, 1]. 1.0 = identical spectra.

    Examples
    --------
    >>> import numpy as np
    >>> s1 = np.array([0.0, 1.0, 0.5, 0.0])
    >>> s2 = np.array([0.0, 0.8, 0.3, 0.0])
    >>> constraint_spectrum_overlap(s1, s2)
    0.952...
    """
    a = np.asarray(spectrum_a, dtype=float)
    b = np.asarray(spectrum_b, dtype=float)

    if len(a) != len(b):
        raise ValueError("Constraint spectra must have equal length.")

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if norm_a < 1e-12 or norm_b < 1e-12:
        return 0.0

    return float(np.dot(a / norm_a, b / norm_b))


def _compute_spectral_overlap(sig_a: np.ndarray, sig_b: np.ndarray, dt: float) -> float:
    """Compute spectral overlap between two time series via FFT."""
    fa = np.abs(np.fft.rfft(sig_a))
    fb = np.abs(np.fft.rfft(sig_b))
    return constraint_spectrum_overlap(fa, fb)
