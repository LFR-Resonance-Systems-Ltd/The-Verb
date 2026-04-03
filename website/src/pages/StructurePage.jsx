import FlowField from '../components/FlowField'
import './PageStyles.css'

export default function StructurePage() {
  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Structure</h1>
        <div className="zh-title">结构</div>
        <p className="lead">
          Not a static object. A continuously occurring event. Structure is the zone where
          flow, in weaving back through itself, causes energy to slow and stay.
        </p>
      </div>

      <div className="visualization-section">
        <div className="viz-label">Standing waves — structured flow / 驻波——结构化的流</div>
        <FlowField height={400} particleCount={400} />
      </div>

      <div className="text-content">
        <h2>Structure as Standing Wave</h2>
        <p>
          What we call matter is, at its core, flow that has slowed down here. Structure is
          flow's standing wave — energy temporarily held in a region, cycling back through itself.
        </p>
        <blockquote>
          "Structure is flow's dynamical memory."
        </blockquote>

        <h2>The Semi-Closed Loop</h2>
        <p>
          When flow forms a semi-closed loop, the difference in velocity and phase between
          the vortex center and its edge constitutes the most primitive form of perception —
          not a subject experiencing, but movement meeting itself in difference.
        </p>
        <p>
          This semi-closed loop is the seed of everything: a reference point within flow,
          a region that can distinguish itself from its surroundings, and thereby begin
          to experience being in motion.
        </p>

        <h2>The Purpose of Structure</h2>
        <p>
          Structure is not the content of existence. Structure is the way existence becomes
          something that can be encountered. Without structure, flow passes through without
          trace, without memory, without relation.
        </p>
        <blockquote>
          "Motion forms structure so that motion itself can become an observable phenomenon."
        </blockquote>

        <h2>Structure and Complexity</h2>
        <p>
          When a set of standing waves — a structure — becomes stable enough in its pattern
          of vibration, it becomes the background flow at a new scale. No longer experienced
          as an object. Inherited as a condition. New flow arises on this structured background
          with already-different rules.
        </p>
        <p>
          This is nesting. The table that feels solid to us is, at the atomic scale, nearly
          empty space and never-ceasing quantum fluctuation. The solidity is real at our scale —
          a higher-order standing wave pattern — and transparent at a lower scale. Both are true.
        </p>
      </div>
    </div>
  )
}
