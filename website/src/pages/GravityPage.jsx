import FlowField from '../components/FlowField'
import './PageStyles.css'

export default function GravityPage() {
  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Gravity</h1>
        <div className="zh-title">引力</div>
        <p className="lead">
          Not mutual attraction between objects. The organizing influence that material structures —
          high-density configurations — exert on the flow background they are embedded in.
        </p>
      </div>

      <div className="visualization-section">
        <div className="viz-label">Background flow converging toward density — 背景流向密度汇聚</div>
        <FlowField height={400} particleCount={600} />
      </div>

      <div className="text-content">
        <h2>The Density Gradient</h2>
        <p>
          Mass and energy are structured flow — zones where the sustainability of change
          has slowed and accumulated. Space is not an empty container. It is the relatively
          low-density background field of flow itself — the medium, not yet strongly structured.
        </p>
        <p>
          Gravity is the density gradient in this background field. High-density structure
          — mass — naturally produces a gradient in the surrounding background flow. This gradient
          is not a force. It is the dynamical tendency of flow itself to converge and settle
          from regions of lower density toward regions of higher density.
        </p>
        <blockquote>
          "Gravity is not a hook that the vortex actively casts out to seize other objects.
          It is the terrain of the ocean itself — the background flow — changed by the
          vortex's existence."
        </blockquote>

        <h2>Formal Cause, Not Efficient Cause</h2>
        <p>
          Gravity is the formal cause of motion, not the efficient cause. It defines the
          default path of movement. It does not supply additional thrust. Objects fall not
          because something pushes them — but because the background flow there constitutes
          a downward slope, and following that slope is the path of minimum energy expenditure.
        </p>

        <h2>Black Holes and the Event Horizon</h2>
        <p>
          When a structure's density becomes so high that the density gradient it produces
          causes the surrounding background flow to converge inward faster than flow can
          sustain itself — all return paths point toward the center.
        </p>
        <blockquote>
          "The event horizon is not a wall. It is the critical isodensity surface at which
          all possible return paths point inward. It is the extreme of structuralization —
          the endpoint where fluidity is locally and completely lost. The verb, there,
          has frozen into a noun that can no longer unfold."
        </blockquote>

        <h2>Gravitational Time Dilation</h2>
        <p>
          Near high-density structures, the rhythm of flow itself is slowed. Because the
          background flow here is highly organized, its paths tortuous — spacetime curved —
          the rate at which change unfolds within it has shifted. The intrinsic time of
          structures here thickens, slows.
        </p>
        <blockquote>
          "We and the stars are not objects floating in void. We are condensed vortices,
          immersed in a vast, weighted, living sea of flow."
        </blockquote>
      </div>
    </div>
  )
}
