"""
Rhythm analysis for The Verb framework.

Rhythm is the universe's first event — born when flow meets itself.
It is flow's self-memory: a predictable echo that flow generates about
its own change through self-reference.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class RhythmAnalysis:
    """
    Result of rhythm analysis on a time series.

    Mirrors the concepts from The Verb: rhythm as selector, memory, scaffold,
    and communication protocol.
    """
    dominant_periods: List[float]
    """The most prominent periods found in the signal."""
    dominant_frequencies: List[float]
    """Corresponding frequencies (1 / period)."""
    power_spectrum: np.ndarray
    """Full power spectrum. Shape: (n_freqs,)"""
    frequencies: np.ndarray
    """Frequency axis. Shape: (n_freqs,)"""
    self_return_times: List[float]
    """Times at which the signal meaningfully returns to near its initial state."""
    rhythmic_stability: float
    """[0, 1] — how stable and self-consistent the rhythm is. High = limit cycle."""
    description: str = ""


def detect_periods(
    time_series: np.ndarray,
    dt: float = 1.0,
    n_top: int = 5,
    min_period: Optional[float] = None,
    max_period: Optional[float] = None,
) -> RhythmAnalysis:
    """
    Detect dominant periods in a time series via FFT power spectrum analysis.

    In the verb-universe, rhythm acts as a selector — filtering from noise
    the changes that are meaningful. This function finds those periods.

    Parameters
    ----------
    time_series : np.ndarray
        1D signal to analyze.
    dt : float
        Sampling interval (time between samples).
    n_top : int
        Number of top periods to return.
    min_period, max_period : float, optional
        Filter detected periods to this range.

    Returns
    -------
    RhythmAnalysis

    Examples
    --------
    >>> import numpy as np
    >>> t = np.linspace(0, 100, 2000)
    >>> sig = np.sin(2 * np.pi * t / 10) + 0.5 * np.sin(2 * np.pi * t / 3)
    >>> result = detect_periods(sig, dt=0.05)
    >>> round(result.dominant_periods[0], 0)
    10.0
    """
    ts = np.asarray(time_series, dtype=float)
    n = len(ts)

    # Detrend and window
    ts = ts - ts.mean()
    window = np.hanning(n)
    fft = np.fft.rfft(ts * window)
    freqs = np.fft.rfftfreq(n, d=dt)
    power = np.abs(fft) ** 2

    # Exclude DC
    freqs = freqs[1:]
    power = power[1:]

    # Apply period filters
    periods = np.where(freqs > 1e-10, 1.0 / freqs, np.inf)
    mask = np.ones(len(periods), dtype=bool)
    if min_period is not None:
        mask &= periods >= min_period
    if max_period is not None:
        mask &= periods <= max_period
    power_filtered = power.copy()
    power_filtered[~mask] = 0.0

    # Find top n peaks
    peak_indices = np.argsort(power_filtered)[::-1][:n_top]
    peak_freqs = freqs[peak_indices].tolist()
    peak_periods = [1.0 / f if f > 1e-10 else np.inf for f in peak_freqs]

    # Self-return times: autocorrelation peaks
    srt = self_return_time(ts, dt=dt)

    # Rhythmic stability: ratio of power in top period to total power
    total_power = power.sum()
    top_power = power[peak_indices[0]] if len(peak_indices) > 0 else 0.0
    stability = float(top_power / total_power) if total_power > 1e-12 else 0.0

    return RhythmAnalysis(
        dominant_periods=peak_periods,
        dominant_frequencies=peak_freqs,
        power_spectrum=np.concatenate([[0.0], power]),  # include DC=0
        frequencies=np.concatenate([[0.0], freqs]),
        self_return_times=srt,
        rhythmic_stability=min(stability * 5, 1.0),  # normalize
        description=(
            f"Dominant period: {peak_periods[0]:.2f} time units, "
            f"stability: {stability:.3f}"
        ),
    )


def self_return_time(
    time_series: np.ndarray,
    dt: float = 1.0,
    threshold: float = 0.7,
    max_returns: int = 10,
) -> List[float]:
    """
    Find the times at which the signal meaningfully returns toward its starting state.

    In the verb-universe, the foundation of rhythm is the topological condition
    under which rhythm becomes possible: a semi-closed loop, return, a repeatable
    phase relationship. This function finds those return times.

    Parameters
    ----------
    time_series : np.ndarray
        1D signal.
    dt : float
        Sampling interval.
    threshold : float
        Autocorrelation threshold for "meaningful return" [0, 1].
    max_returns : int
        Maximum number of return times to find.

    Returns
    -------
    List[float]
        List of times (in original time units) when the signal returns.

    Examples
    --------
    >>> import numpy as np
    >>> t = np.linspace(0, 40 * np.pi, 4000)
    >>> sig = np.sin(t)
    >>> returns = self_return_time(sig, dt=t[1] - t[0])
    >>> round(returns[0], 1)
    6.3
    """
    ts = np.asarray(time_series, dtype=float)
    n = len(ts)
    ts_norm = ts - ts.mean()
    std = ts_norm.std()
    if std < 1e-12:
        return []
    ts_norm /= std

    max_lag = n // 2
    autocorr = np.correlate(ts_norm, ts_norm, mode='full')[n - 1:n - 1 + max_lag]
    autocorr /= autocorr[0] + 1e-12

    # Find peaks above threshold
    return_times = []
    for i in range(1, len(autocorr) - 1):
        if (autocorr[i] > threshold and
                autocorr[i] >= autocorr[i - 1] and
                autocorr[i] >= autocorr[i + 1]):
            return_times.append(i * dt)
            if len(return_times) >= max_returns:
                break

    return return_times
