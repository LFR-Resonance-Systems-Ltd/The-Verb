import { useState } from 'react'
import AttractorSketch from '../components/AttractorSketch'
import './PageStyles.css'

const ATTRACTOR_TYPES = [
  {
    key: 'fixed',
    label: 'Fixed-Point',
    zh: '定点吸引子',
    description: 'The system tends toward a single point, then stops changing. A pendulum at rest. Complete forgetting. Recursion depth = 0.',
    examples: 'Pendulum at rest · Crystal at 0K · Death · Absolute forgetting',
    zh_examples: '静止的摆 · 绝对零度的晶体 · 死亡 · 彻底遗忘',
  },
  {
    key: 'limit-cycle',
    label: 'Limit Cycle',
    zh: '极限环吸引子',
    description: 'The system tends toward a periodic orbit, cycling repeatedly. The system sustains itself within the cycle — but generates no new information.',
    examples: 'Heartbeat · Breath · Circadian rhythm · Habit · Seasonal cycle',
    zh_examples: '心跳 · 呼吸 · 昼夜节律 · 习惯 · 季节循环',
  },
  {
    key: 'strange',
    label: 'Strange Attractor',
    zh: '奇异吸引子',
    description: 'Trajectories never repeat, yet are constrained within a finite space. The system remains open within constraint — holds chaos within order.',
    examples: 'Weather · Nervous system · Stream of consciousness · Identity · How a person becomes themselves',
    zh_examples: '天气 · 神经系统 · 意识流 · 身份认同 · 一个人如何成为自己',
  },
]

export default function AttractorsPage() {
  const [selected, setSelected] = useState('strange')
  const current = ATTRACTOR_TYPES.find(a => a.key === selected)

  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Attractors</h1>
        <div className="zh-title">吸引子</div>
        <p className="lead">
          Not a thing. Not an endpoint. Not a goal. An attractor is the region where
          a system tends to remain within state space — the dynamical reason structure can be maintained.
        </p>
      </div>

      <div className="attractor-tabs">
        {ATTRACTOR_TYPES.map(a => (
          <button
            key={a.key}
            className={`attractor-tab ${selected === a.key ? 'active' : ''}`}
            onClick={() => setSelected(a.key)}
          >
            {a.label} / {a.zh}
          </button>
        ))}
      </div>

      <div className="visualization-section">
        <div className="viz-label">{current.label} — {current.zh}</div>
        <AttractorSketch type={selected} height={420} />
      </div>

      <div className="text-content">
        <p style={{ fontStyle: 'italic', color: 'var(--fg-muted)' }}>{current.description}</p>
        <p style={{ marginTop: '0.5rem', fontSize: '0.9rem', color: 'var(--fg-muted)' }}>
          <strong>Examples:</strong> {current.examples}<br />
          <span style={{ letterSpacing: '0.08em' }}>{current.zh_examples}</span>
        </p>

        <h2>Attractors and Identity</h2>
        <p>
          Identity is not a substance. Identity is the attractor type and location where
          a system dwells over time.
        </p>
        <blockquote>
          "To say <em>I am myself</em> is to say: no matter how the parameters are perturbed,
          my trajectory will eventually return to this region. Not unchanging. But returnable."
        </blockquote>

        <h2>Structure Is the Fossil of an Attractor</h2>
        <p>
          The heart's structure is not the attractor. The heart's periodic beating is the attractor.
          The anatomical structure is only the attractor's manifestation at the scale of anatomy.
          Structure is what remains when the dynamical process has left its imprint in matter.
        </p>

        <h2>Attractor Migration</h2>
        <p>
          A system can leave one attractor and enter another. This is a phase transition.
          Water from liquid to vapor. Childhood to adulthood. The conversion of belief.
          Migration itself is not rupture. Rupture is leaving with nowhere to go.
        </p>
        <blockquote>
          "Flow and attractors: Flow is not an attractor. Flow is the background field
          within which all attractors can appear."
        </blockquote>
      </div>
    </div>
  )
}
