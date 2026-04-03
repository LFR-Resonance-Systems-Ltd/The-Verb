"""
Tests for verb_dynamics library.
"""
import numpy as np
import pytest


def test_lorenz_shape():
    from verb_dynamics.attractors import lorenz, AttractorType
    result = lorenz(steps=1000)
    assert result.trajectory.shape == (1000, 3)
    assert result.attractor_type == AttractorType.STRANGE


def test_limit_cycle_shape():
    from verb_dynamics.attractors import limit_cycle, AttractorType
    result = limit_cycle(steps=500)
    assert result.trajectory.shape == (500, 2)
    assert result.attractor_type == AttractorType.LIMIT_CYCLE


def test_fixed_point_converges():
    from verb_dynamics.attractors import fixed_point_system, AttractorType
    result = fixed_point_system(steps=1000)
    # Final positions should be close to zero
    traj = result.trajectory
    final = traj[-1].reshape(-1, 2)
    assert np.abs(final).max() < 0.1
    assert result.attractor_type == AttractorType.FIXED_POINT


def test_classify_periodic():
    from verb_dynamics.attractors import classify, AttractorType
    t = np.linspace(0, 100 * np.pi, 10000)
    sig = np.sin(t)
    result = classify(sig)
    assert result == AttractorType.LIMIT_CYCLE


def test_classify_constant():
    from verb_dynamics.attractors import classify, AttractorType
    sig = np.ones(500) * 3.14
    result = classify(sig)
    assert result == AttractorType.FIXED_POINT


def test_resonance_coupling_shape():
    from verb_dynamics.resonance import couple
    result = couple(duration=20.0, dt=0.1)
    n = len(result.times)
    assert result.trajectory_a.shape == (n,)
    assert result.trajectory_b.shape == (n,)
    assert result.interface.shape == (n,)


def test_resonance_coupling_fate_categories():
    from verb_dynamics.resonance import couple
    result_strong = couple(coupling_strength=0.8, duration=20.0, dt=0.1)
    assert result_strong.attractor_fate == "fusion"

    result_weak = couple(coupling_strength=0.05, duration=20.0, dt=0.1)
    assert result_weak.attractor_fate == "no_coupling"


def test_constraint_spectrum_overlap():
    from verb_dynamics.resonance import constraint_spectrum_overlap
    s1 = np.array([0.0, 1.0, 0.5, 0.0])
    s2 = np.array([0.0, 1.0, 0.5, 0.0])
    assert constraint_spectrum_overlap(s1, s2) == pytest.approx(1.0)

    s3 = np.array([1.0, 0.0, 0.0, 0.0])
    s4 = np.array([0.0, 0.0, 0.0, 1.0])
    assert constraint_spectrum_overlap(s3, s4) == pytest.approx(0.0)


def test_flow_field_shape():
    from verb_dynamics.flow_field import perlin_field
    field = perlin_field(width=30, height=20)
    assert field.vx.shape == (20, 30)
    assert field.vy.shape == (20, 30)
    assert field.density.shape == (20, 30)


def test_flow_field_curl():
    from verb_dynamics.flow_field import perlin_field
    field = perlin_field(width=30, height=30)
    curl = field.curl()
    assert curl.shape == (30, 30)
    # Should have some nonzero curl (vortex formation)
    assert np.abs(curl).max() > 0


def test_nesting_hierarchy():
    from verb_dynamics.nesting import build_hierarchy, print_hierarchy
    root = build_hierarchy()
    assert root.name == "Background Flow"
    layers = root.all_layers()
    assert len(layers) == 8
    # Depth ordering
    depths = [l.depth for l in layers]
    assert depths == list(range(8))
    # Print shouldn't raise
    text = print_hierarchy(root)
    assert "Consciousness" in text


def test_nesting_effective_density():
    from verb_dynamics.nesting import NestingLayer
    root = NestingLayer("Flow", scale=1e-35, density=0.01)
    child = NestingLayer("Atom", scale=1e-10, density=0.5)
    root.add_child(child)
    # Effective density of child should be higher than its own density
    assert child.effective_density() > child.density


def test_rhythm_detect_periods():
    from verb_dynamics.rhythm import detect_periods
    t = np.linspace(0, 200, 4000)
    sig = np.sin(2 * np.pi * t / 10) + 0.3 * np.random.default_rng(0).standard_normal(4000)
    result = detect_periods(sig, dt=t[1] - t[0])
    # Dominant period should be close to 10
    assert abs(result.dominant_periods[0] - 10.0) < 1.5


def test_self_return_time():
    from verb_dynamics.rhythm import self_return_time
    t = np.linspace(0, 40 * np.pi, 4000)
    sig = np.sin(t)
    returns = self_return_time(sig, dt=t[1] - t[0])
    assert len(returns) > 0
    # First return near 2*pi ~= 6.28
    assert abs(returns[0] - 2 * np.pi) < 1.0
