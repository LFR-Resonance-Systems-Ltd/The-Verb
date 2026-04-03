import FlowField from '../components/FlowField'
import './PageStyles.css'

export default function FlowPage() {
  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Flow</h1>
        <div className="zh-title">流</div>
        <p className="lead">
          The primordial condition. Beginningless, endless, undivided. Not a substance —
          the very process within which all structures appear.
        </p>
      </div>

      <div className="visualization-section">
        <div className="viz-label">Live visualization — Perlin noise flow field</div>
        <FlowField height={500} particleCount={800} />
      </div>

      <div className="text-content">
        <h2>What Flow Is Not</h2>
        <p>
          Flow is not water. Not wind. Not a metaphor for energy. These are all structures —
          local patterns that flow has already formed. Flow itself precedes all of them.
          It is the condition within which any pattern can appear.
        </p>
        <p>
          Flow has no origin and no end. The search for a "first cause" is a narrative break
          point that human thinking imposes on continuous change. Flow itself has no such break.
          It has always been.
        </p>

        <h2>The First Encounter</h2>
        <p>
          Pure flow has no self — because it has no boundary of difference. When flow forms a
          semi-closed loop, it generates a relatively stable reference point. Only with a reference
          point does flow first sense that it is moving.
        </p>
        <blockquote>
          "Motion forms structure so that motion itself can become an observable phenomenon.
          Structure is not a static object. Structure is a continuously occurring event."
        </blockquote>

        <h2>Substance and Flow</h2>
        <p>
          If existence is understood as a continuous spectrum running from pure flow to pure substance:
          the high-density end — vibrational patterns are highly repetitive, stable, self-coherent.
          The low-density end — patterns are novel, mutable, open. Time feels light or eternal.
        </p>
        <blockquote>
          "Substance is flow in slow motion. Flow is substance on fast-forward."
        </blockquote>

        <h2>Why Flow Matters</h2>
        <p>
          Starting from flow rather than from particles or fields changes everything. It means
          structure is derivative, not primary. Consciousness is not separate from matter —
          both are configurations of the same underlying process. Ethics is not imposed from outside
          — it is the intrinsic law by which a flowing system remains coherent.
        </p>
        <p>
          The visualization above shows particles tracing Perlin noise vector fields — a simple
          model of how flow, guided by internal gradients, spontaneously produces organized,
          complex-looking motion without any external director.
        </p>
      </div>
    </div>
  )
}
