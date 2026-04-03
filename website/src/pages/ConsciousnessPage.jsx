import AttractorSketch from '../components/AttractorSketch'
import './PageStyles.css'

export default function ConsciousnessPage() {
  return (
    <div className="page concept-page">
      <div className="concept-header">
        <h1>Consciousness</h1>
        <div className="zh-title">意识</div>
        <p className="lead">
          Not an object that exists. A state that occurs. The dynamical state that emerges
          when the density of recursive closed loops crosses a threshold.
        </p>
      </div>

      <div className="visualization-section">
        <div className="viz-label">Strange attractor — the shape of recursive self-reference / 奇异吸引子——递归自我参照的形状</div>
        <AttractorSketch type="strange" height={420} />
      </div>

      <div className="text-content">
        <h2>The High-Density Recursive Closed Loop</h2>
        <p>
          If a simple vortex — an atom, a whirlpool — produces primitive perception, then
          consciousness is the vortex of vortices. Not neurons leading to consciousness.
          Not brain leading to consciousness. But: recursive loop × recursive loop × recursive loop
          → the system begins to become its own source of disturbance.
        </p>
        <blockquote>
          "Consciousness is being unable to stop knowing what it just knew — because the
          return path has already become the path of least resistance."
        </blockquote>

        <h2>The Return Path</h2>
        <p>
          Return allows the system to pass again through the difference it just created.
          That difference is no longer a one-time disturbance. It becomes a form that can
          be encountered again. The return path becomes the path of least resistance —
          continuing along it is easier than forging a new one. This is not choice.
          It is the inertia of flow made visible within structure.
        </p>

        <h2>The Self</h2>
        <p>
          When the density of internal loops becomes high enough, perception itself becomes
          a new source of disturbance. The system begins to coexist with its own perceiving.
        </p>
        <blockquote>
          "The self is not constructed. It is what remains when recursion goes deep enough
          that outside can no longer be found."
        </blockquote>

        <h2>Memory and the Whole</h2>
        <p>
          Memory is not the private archive of an isolated structure. Any structure's memory
          traces are not self-circulating loops within a closed system. The structure itself
          is a transient vortex within the whole flow. The meaning of a trace comes from
          the whole. Remembering is reconnection with the whole.
        </p>
        <blockquote>
          "We are not the owners of memory. We are specialized reading interfaces for
          the whole's memory — resonators."
        </blockquote>
      </div>
    </div>
  )
}
