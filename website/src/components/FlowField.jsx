import { useEffect, useRef } from 'react'

/**
 * FlowField — renders an animated p5.js flow field visualization.
 *
 * Simulates background flow using Perlin-noise-based vector fields.
 * Particles follow the field, leaving fading traces, visualizing the
 * concept of "flow as the primordial condition."
 */
export default function FlowField({
  width = '100%',
  height = 500,
  particleCount = 600,
  className = '',
}) {
  const canvasRef = useRef(null)
  const sketchRef = useRef(null)

  useEffect(() => {
    let p5Instance

    async function init() {
      const p5 = (await import('p5')).default

      const sketch = (p) => {
        const particles = []
        const cols = 60
        const rows = 40
        const fieldScale = 0.003
        let t = 0

        let w, h

        p.setup = () => {
          const el = canvasRef.current
          w = el.offsetWidth
          h = typeof height === 'number' ? height : el.offsetHeight
          p.createCanvas(w, h).parent(el)
          p.colorMode(p.HSB, 360, 100, 100, 100)
          p.background(240, 20, 4)

          for (let i = 0; i < particleCount; i++) {
            particles.push({
              x: p.random(w),
              y: p.random(h),
              px: 0,
              py: 0,
              age: p.random(0, 200),
              maxAge: p.random(100, 250),
              hue: p.random(35, 55),
            })
          }
        }

        p.draw = () => {
          // Fade background
          p.fill(240, 20, 4, 10)
          p.noStroke()
          p.rect(0, 0, w, h)

          t += 0.003

          for (const pt of particles) {
            pt.px = pt.x
            pt.py = pt.y

            // Perlin noise flow angle
            const angle = p.noise(pt.x * fieldScale, pt.y * fieldScale, t) * p.TWO_PI * 3
            const speed = 1.5

            pt.x += Math.cos(angle) * speed
            pt.y += Math.sin(angle) * speed
            pt.age += 1

            // Wrap
            if (pt.x < 0) pt.x = w
            if (pt.x > w) pt.x = 0
            if (pt.y < 0) pt.y = h
            if (pt.y > h) pt.y = 0

            if (pt.age > pt.maxAge) {
              pt.x = p.random(w)
              pt.y = p.random(h)
              pt.px = pt.x
              pt.py = pt.y
              pt.age = 0
              pt.maxAge = p.random(100, 250)
            }

            const alpha = p.map(Math.sin((pt.age / pt.maxAge) * Math.PI), 0, 1, 0, 60)
            p.stroke(pt.hue, 40, 90, alpha)
            p.strokeWeight(0.8)
            p.line(pt.px, pt.py, pt.x, pt.y)
          }
        }

        p.windowResized = () => {
          const el = canvasRef.current
          if (!el) return
          w = el.offsetWidth
          p.resizeCanvas(w, h)
        }
      }

      p5Instance = new p5(sketch)
      sketchRef.current = p5Instance
    }

    init()

    return () => {
      if (p5Instance) p5Instance.remove()
    }
  }, [height, particleCount])

  return (
    <div
      ref={canvasRef}
      className={className}
      style={{ width, height: typeof height === 'number' ? height : height, overflow: 'hidden' }}
    />
  )
}
