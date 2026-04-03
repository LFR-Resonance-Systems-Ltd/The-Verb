import FlowField from '../components/FlowField'
import './PageStyles.css'

export default function Home() {
  return (
    <div className="page home-page">
      <section className="hero">
        <FlowField height={600} particleCount={800} className="hero-canvas" />
        <div className="hero-text">
          <h1>
            <span className="h1-en">The Verb</span>
            <span className="h1-zh">动词</span>
          </h1>
          <p className="subtitle">Notes on How Existence Moves</p>
          <p className="subtitle-zh">关于存在如何运动的笔记</p>
          <p className="tagline">
            The universe is not a collection of things. It is a continuous, beginningless,
            endless process of flow. You are inside it. Not observing it.
          </p>
          <p className="tagline tagline-zh">
            宇宙不是事物的集合。它是一个连续的、无始无终的流的过程。你在其中。不是在观察它。
          </p>
        </div>
      </section>

      <section className="concepts-grid section">
        <h2 className="section-title">Core Concepts <span className="zh">核心概念</span></h2>
        <div className="grid">
          {CONCEPTS.map(({ path, en, zh, quote }) => (
            <a key={path} href={path} className="concept-card">
              <div className="concept-en">{en}</div>
              <div className="concept-zh">{zh}</div>
              <div className="concept-quote">{quote}</div>
            </a>
          ))}
        </div>
      </section>

      <section className="premise section">
        <h2 className="section-title">The Premise <span className="zh">前提</span></h2>
        <div className="premise-list">
          {PREMISES.map((p, i) => (
            <div key={i} className="premise-item">
              <span className="premise-num">{String(i + 1).padStart(2, '0')}</span>
              <div>
                <p className="premise-en">{p.en}</p>
                <p className="premise-zh">{p.zh}</p>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  )
}

const CONCEPTS = [
  { path: '/flow', en: 'Flow', zh: '流', quote: 'The condition within which all structures appear.' },
  { path: '/structure', en: 'Structure', zh: '结构', quote: "Flow's dynamical memory — a continuously occurring event." },
  { path: '/attractors', en: 'Attractors', zh: '吸引子', quote: "Flow's temporary self-dwelling. Identity is returnable, not unchanging." },
  { path: '/resonance', en: 'Resonance', zh: '共振', quote: 'The self seeing itself in another structure.' },
  { path: '/consciousness', en: 'Consciousness', zh: '意识', quote: 'The high-density recursive closed loop. A state that occurs, not an object that exists.' },
  { path: '/gravity', en: 'Gravity', zh: '引力', quote: 'The convergence tendency produced by flow\'s density gradient.' },
  { path: '/responsibility', en: 'Responsibility', zh: '责任', quote: 'Circuit awareness × the choice not to break.' },
]

const PREMISES = [
  { en: 'The universe is a verb, not a noun.', zh: '宇宙是一个动词，不是名词。' },
  { en: 'Cause is narrative, not fact.', zh: '因果是叙事，不是事实。' },
  { en: 'Structure is flow\'s dynamical memory.', zh: '结构是流的动力学记忆。' },
  { en: 'There is no energy. There is only the relay of ordered-ness.', zh: '没有能量。只有有序性的接力。' },
  { en: 'Observation is not seeing. It is asking.', zh: '观察不是看。它是问。' },
  { en: 'Reality is the place where you cannot not be yourself.', zh: '现实是你无法不成为自己的地方。' },
]
