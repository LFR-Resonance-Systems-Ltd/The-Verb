import ResonanceSketch from '../components/ResonanceSketch'
import './PageStyles.css'

export default function ResonancePage() {
  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Resonance</h1>
        <div className="zh-title">共振</div>
        <p className="lead">
          Not synchronization. Not agreement. Not harmony. Those are outcomes.
          Resonance is the mechanism: the coupling state that necessarily emerges
          when the constraint spectra of two systems reach commensurability at some scale.
        </p>
      </div>

      <div className="visualization-section">
        <div className="viz-label">Two coupled oscillators — press Resonate to couple / 按下共振键以耦合</div>
        <ResonanceSketch height={350} />
      </div>

      <div className="text-content">
        <h2>What Resonance Is</h2>
        <p>
          Two systems each carry rhythm (recursive periods in time), pattern (recursive
          structure in space), and a constraint spectrum (the set of frequencies that can
          be activated). When their constraint spectra share overlapping frequency bands,
          energy begins to accumulate, disturbance begins to synchronize, information
          begins to resonate.
        </p>
        <blockquote>
          "When resonance occurs, you cannot say who is vibrating. It is not A's vibration
          transferring to B. It is A and B's vibrations becoming a new phenomenon at their
          interface — a third existence they generate together."
        </blockquote>

        <h2>The Levels of Resonance</h2>
        <p>
          <strong>Physical:</strong> A tuning fork sounds — another follows. Condition: frequency matching.<br />
          <strong>Biological:</strong> Heartbeats synchronize. Breath synchronizes in a choir. Condition: rhythm + perceptual feedback.<br />
          <strong>Cognitive:</strong> Two people arrive at the same thought. Condition: recursive structures commensurable + symbolic coupling.<br />
          <strong>Existential:</strong> No language needed. No action needed. Simply being present — and feeling together.
        </p>

        <h2>The Cost of Resonance</h2>
        <p>
          Resonance is not free. To enter resonance, a system must expend energy to maintain
          coupling, surrender part of its autonomy, and accept the risk of being drawn away
          from its own trajectory.
        </p>
        <blockquote>
          "Too strong a resonance: the self dissolves. Too weak: coupling never forms.
          Resonance intensity = coupling depth × energy budget × capacity for risk."
        </blockquote>

        <h2>Resonance and Attractors</h2>
        <p>
          After deep resonance, three fates are possible: attractor fusion (the two systems
          merge into one), attractor migration (each retains its structure but shifts toward
          the other), or the emergence of a new attractor — the "third" — that exists only
          within the coupling relation.
        </p>
        <blockquote>
          "After the roots meet — the trees are still two trees. But their growth rhythms
          have migrated. They are each still themselves. But no longer only themselves."
        </blockquote>
      </div>
    </div>
  )
}
