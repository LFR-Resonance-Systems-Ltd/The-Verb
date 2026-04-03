import { useEffect, useRef } from 'react'

/**
 * AttractorSketch — visualizes three attractor types from The Verb framework:
 *   1. Fixed-point attractor (convergence to stillness)
 *   2. Limit cycle attractor (periodic orbit — heartbeat, breath)
 *   3. Strange attractor (Lorenz-like — consciousness, identity)
 *
 * @param {string} type - 'fixed' | 'limit-cycle' | 'strange'
 */
export default function AttractorSketch({ type = 'strange', width = '100%', height = 400 }) {
  const canvasRef = useRef(null)

  useEffect(() => {
    let p5Instance

    async function init() {
      const p5 = (await import('p5')).default

      const sketch = (p) => {
        let w, h
        // Lorenz state
        let x = 0.1, y = 0, z = 0
        const sigma = 10, rho = 28, beta = 8 / 3
        const dt = 0.005
        const trail = []
        const MAX_TRAIL = 2000

        // Limit cycle state
        let theta = 0

        // Fixed point state
        const fixedParticles = []

        p.setup = () => {
          const el = canvasRef.current
          w = el.offsetWidth
          h = typeof height === 'number' ? height : el.offsetHeight
          p.createCanvas(w, h).parent(el)
          p.colorMode(p.HSB, 360, 100, 100, 100)
          p.background(240, 20, 4)
          p.noFill()

          if (type === 'fixed') {
            for (let i = 0; i < 80; i++) {
              fixedParticles.push({
                x: p.random(-w / 2, w / 2),
                y: p.random(-h / 2, h / 2),
                vx: 0, vy: 0,
              })
            }
          }
        }

        p.draw = () => {
          p.background(240, 20, 4, 15)
          p.translate(w / 2, h / 2)

          if (type === 'strange') {
            drawLorenz(p)
          } else if (type === 'limit-cycle') {
            drawLimitCycle(p)
          } else {
            drawFixedPoint(p)
          }
        }

        function drawLorenz(p) {
          // Euler integration of Lorenz system
          for (let i = 0; i < 3; i++) {
            const dx = sigma * (y - x)
            const dy = x * (rho - z) - y
            const dz = x * y - beta * z
            x += dx * dt
            y += dy * dt
            z += dz * dt
            trail.push({ x, y, z })
          }
          if (trail.length > MAX_TRAIL) trail.splice(0, trail.length - MAX_TRAIL)

          const scale = 8
          for (let i = 1; i < trail.length; i++) {
            const alpha = p.map(i, 0, trail.length, 0, 70)
            const hue = p.map(trail[i].z, 0, 50, 35, 55)
            p.stroke(hue, 60, 90, alpha)
            p.strokeWeight(0.8)
            p.line(
              trail[i - 1].x * scale,
              trail[i - 1].z * scale - h * 0.3,
              trail[i].x * scale,
              trail[i].z * scale - h * 0.3,
            )
          }
        }

        function drawLimitCycle(p) {
          const R = Math.min(w, h) * 0.3
          const r = R * 0.08
          theta += 0.02

          // Draw orbit ring
          p.stroke(45, 30, 50, 40)
          p.strokeWeight(1)
          p.ellipse(0, 0, R * 2, R * 2)

          // Draw moving particle
          const px = Math.cos(theta) * R
          const py = Math.sin(theta) * R

          // Trailing arc
          p.beginShape()
          for (let a = theta - Math.PI * 1.5; a <= theta; a += 0.05) {
            const alpha = p.map(a, theta - Math.PI * 1.5, theta, 0, 80)
            p.stroke(45, 50, 90, alpha)
            p.strokeWeight(1.5)
            p.vertex(Math.cos(a) * R, Math.sin(a) * R)
          }
          p.endShape()

          // Particle
          p.noStroke()
          p.fill(45, 80, 100, 90)
          p.ellipse(px, py, r * 2, r * 2)

          // Glow
          p.fill(45, 60, 100, 20)
          p.ellipse(px, py, r * 6, r * 6)
        }

        function drawFixedPoint(p) {
          const cx = 0, cy = 0

          for (const pt of fixedParticles) {
            // Pull toward center
            const dx = cx - pt.x
            const dy = cy - pt.y
            const dist = Math.sqrt(dx * dx + dy * dy)

            pt.vx += dx * 0.01
            pt.vy += dy * 0.01
            pt.vx *= 0.92
            pt.vy *= 0.92

            pt.x += pt.vx
            pt.y += pt.vy

            const alpha = p.map(dist, 0, Math.max(w, h) / 2, 20, 80)
            p.stroke(45, 40, 85, alpha)
            p.strokeWeight(0.8)
            p.point(pt.x, pt.y)

            // Draw velocity line
            if (dist > 2) {
              p.stroke(45, 50, 90, 25)
              p.line(pt.x, pt.y, pt.x + pt.vx * 8, pt.y + pt.vy * 8)
            }
          }

          // Center point
          p.noStroke()
          p.fill(45, 70, 100, 80)
          p.ellipse(0, 0, 8, 8)
          p.fill(45, 50, 100, 20)
          p.ellipse(0, 0, 24, 24)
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
  }, [type, height])

  return (
    <div
      ref={canvasRef}
      style={{ width, height: typeof height === 'number' ? height : height, overflow: 'hidden' }}
    />
  )
}
