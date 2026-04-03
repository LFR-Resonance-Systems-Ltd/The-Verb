import { useEffect, useRef, useState } from 'react'

/**
 * ResonanceSketch — visualizes two coupled oscillators reaching resonance.
 *
 * Two wave systems approach each other. When their frequency bands overlap,
 * a third interference pattern emerges at their interface.
 */
export default function ResonanceSketch({ width = '100%', height = 350 }) {
  const canvasRef = useRef(null)
  const [coupled, setCoupled] = useState(false)
  const coupledRef = useRef(false)

  useEffect(() => {
    coupledRef.current = coupled
  }, [coupled])

  useEffect(() => {
    let p5Instance

    async function init() {
      const p5 = (await import('p5')).default

      const sketch = (p) => {
        let w, h
        let t = 0

        // System A: slower oscillator
        const A = { freq: 1.0, phase: 0, amp: 60, color: [35, 70, 85] }
        // System B: faster oscillator  
        const B = { freq: 1.618, phase: Math.PI / 3, amp: 60, color: [200, 60, 80] }

        p.setup = () => {
          const el = canvasRef.current
          w = el.offsetWidth
          h = typeof height === 'number' ? height : 350
          p.createCanvas(w, h).parent(el)
          p.colorMode(p.HSB, 360, 100, 100, 100)
        }

        p.draw = () => {
          p.background(240, 20, 4)
          t += 0.015

          const isCoupled = coupledRef.current
          const centerY = h / 2

          // Smoothly shift frequencies toward each other when coupled
          if (isCoupled) {
            A.freq += (1.2 - A.freq) * 0.01
            B.freq += (1.2 - B.freq) * 0.01
          } else {
            A.freq += (1.0 - A.freq) * 0.01
            B.freq += (1.618 - B.freq) * 0.01
          }

          const points = 300
          const dx = w / points

          // Draw System A
          p.stroke(...A.color, isCoupled ? 50 : 80)
          p.strokeWeight(1.5)
          p.noFill()
          p.beginShape()
          for (let i = 0; i <= points; i++) {
            const ratio = i / points
            const x = i * dx
            const angle = ratio * Math.PI * 8 * A.freq + t * A.freq
            const y = centerY - h * 0.18 + Math.sin(angle + A.phase) * A.amp
            p.vertex(x, y)
          }
          p.endShape()

          // Draw System B
          p.stroke(...B.color, isCoupled ? 50 : 80)
          p.strokeWeight(1.5)
          p.beginShape()
          for (let i = 0; i <= points; i++) {
            const ratio = i / points
            const x = i * dx
            const angle = ratio * Math.PI * 8 * B.freq + t * B.freq
            const y = centerY + h * 0.18 + Math.sin(angle + B.phase) * B.amp
            p.vertex(x, y)
          }
          p.endShape()

          // Draw interference / third phenomenon when coupled
          if (isCoupled) {
            const blend = Math.abs(Math.sin(t * 0.3))
            p.stroke(45, 80, 100, 40 + blend * 50)
            p.strokeWeight(2)
            p.beginShape()
            for (let i = 0; i <= points; i++) {
              const ratio = i / points
              const x = i * dx
              const aA = ratio * Math.PI * 8 * A.freq + t * A.freq
              const aB = ratio * Math.PI * 8 * B.freq + t * B.freq
              // Interference: sum of both, modulated
              const y = centerY + (Math.sin(aA + A.phase) + Math.sin(aB + B.phase)) * 0.5 * A.amp
              p.vertex(x, y)
            }
            p.endShape()

            // Label: third phenomenon
            p.noStroke()
            p.fill(45, 60, 100, 60)
            p.textFont('EB Garamond, Georgia, serif')
            p.textSize(13)
            p.textAlign(p.CENTER)
            p.text('third phenomenon / 第三现象', w / 2, centerY + 16)
          }

          // Labels for A and B
          p.noStroke()
          p.textFont('EB Garamond, Georgia, serif')
          p.textSize(12)
          p.textAlign(p.LEFT)
          p.fill(...A.color, 70)
          p.text(`System A  freq: ${A.freq.toFixed(2)}`, 16, centerY - h * 0.18 - A.amp - 10)
          p.fill(...B.color, 70)
          p.text(`System B  freq: ${B.freq.toFixed(2)}`, 16, centerY + h * 0.18 + B.amp + 22)
        }

        p.windowResized = () => {
          const el = canvasRef.current
          if (!el) return
          w = el.offsetWidth
          p.resizeCanvas(w, h)
        }
      }

      p5Instance = new p5(sketch)
    }

    init()
    return () => { if (p5Instance) p5Instance.remove() }
  }, [height])

  return (
    <div>
      <div
        ref={canvasRef}
        style={{ width, height: typeof height === 'number' ? height : 350, overflow: 'hidden' }}
      />
      <div style={{ textAlign: 'center', marginTop: '1rem' }}>
        <button
          onClick={() => setCoupled(c => !c)}
          style={{
            background: coupled ? 'rgba(196,176,138,0.2)' : 'transparent',
            border: '1px solid rgba(196,176,138,0.4)',
            color: '#c4b08a',
            padding: '0.5rem 1.5rem',
            borderRadius: '4px',
            cursor: 'pointer',
            fontFamily: 'EB Garamond, Georgia, serif',
            fontSize: '1rem',
            letterSpacing: '0.04em',
            transition: 'background 0.3s',
          }}
        >
          {coupled ? 'Decouple / 解耦' : 'Resonate / 共振'}
        </button>
      </div>
    </div>
  )
}
