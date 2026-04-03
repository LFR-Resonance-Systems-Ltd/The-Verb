# verb-dynamics — A Dynamical Systems Library for The Verb Framework
# 动词动力学——《动词》框架的动力系统库

A Python library implementing computational models of the concepts in
*The Verb: Notes on How Existence Moves*. Provides tools for simulating
and analyzing attractors, resonance coupling, nested structure emergence,
and flow field dynamics.

## Installation (安装)

```bash
pip install -e .
```

Or with all optional dependencies:

```bash
pip install -e ".[viz,notebook]"
```

## Quick Start (快速开始)

```python
from verb_dynamics import attractors, resonance, flow

# Simulate a Lorenz strange attractor (consciousness model)
traj = attractors.lorenz(steps=10000, sigma=10, rho=28, beta=8/3)

# Classify attractor type from a time series
atype = attractors.classify(time_series)

# Simulate two coupled oscillators reaching resonance
a, b, interface = resonance.couple(
    freq_a=1.0, freq_b=1.618,
    coupling_strength=0.3,
    duration=100
)

# Compute a Perlin noise flow field
field = flow.perlin_field(width=100, height=100, scale=0.05, seed=42)
```

## Modules (模块)

| Module | Description |
|--------|-------------|
| `verb_dynamics.attractors` | Attractor modeling, simulation, classification |
| `verb_dynamics.resonance` | Resonance coupling simulation, constraint spectrum matching |
| `verb_dynamics.nesting` | Nested structure emergence, scale hierarchy modeling |
| `verb_dynamics.flow_field` | Flow field computation, density gradients, Perlin noise |
| `verb_dynamics.rhythm` | Rhythm analysis, frequency detection, self-return timing |

## Examples (示例)

See the `examples/` directory for Jupyter notebooks demonstrating each concept.

## License

MIT
