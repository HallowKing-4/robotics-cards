import { useCallback, useEffect, useRef, useState } from 'react'
import type { PointerEvent as RPointerEvent } from 'react'

/**
 * Physical 3D card: drag to rotate about the vertical axis, flick to spin with momentum,
 * then settle face-forward. The two faces are transformed independently (each gets its own
 * perspective()+rotateY and a soft opacity ramp) so it still works when WebKit flattens
 * preserve-3d through an ancestor. A rAF loop runs only while something is moving.
 */
const PERSPECTIVE = 1100
const DEG = Math.PI / 180

export function useSpin(opts: { enabled: boolean; resetKey: string }) {
  const { enabled, resetKey } = opts
  const rootRef = useRef<HTMLDivElement>(null)
  const [flipped, setFlipped] = useState(false)
  const flippedRef = useRef(false)
  const reduced = useRef(false)

  const st = useRef({
    angle: 0, // degrees, continuous
    tilt: 0,
    vel: 0, // deg / s
    target: null as number | null,
    raf: 0,
    last: 0,
    // gesture
    down: false,
    dragging: false,
    sx: 0,
    sy: 0,
    a0: 0,
    samples: [] as { t: number; a: number }[],
    pid: -1,
    suppressClick: false,
  })

  useEffect(() => {
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)')
    const on = () => (reduced.current = mq.matches)
    on()
    mq.addEventListener?.('change', on)
    return () => mq.removeEventListener?.('change', on)
  }, [])

  const paint = useCallback(() => {
    const root = rootRef.current
    if (!root) return
    const s = st.current
    const front = root.querySelector<HTMLElement>('.face.front')
    const back = root.querySelector<HTMLElement>('.face.back')
    if (!front || !back) return
    const c = Math.cos(s.angle * DEG)
    const fo = Math.max(0, Math.min(1, 0.5 + c * 5))
    const bo = 1 - fo
    const shade = ((1 - Math.abs(c)) * 0.55).toFixed(3)
    if (reduced.current) {
      front.style.transform = back.style.transform = ''
      ;(front.style as any).webkitTransform = (back.style as any).webkitTransform = ''
    } else {
      const f = `perspective(${PERSPECTIVE}px) rotateX(${s.tilt.toFixed(2)}deg) rotateY(${s.angle.toFixed(2)}deg)`
      const b = `perspective(${PERSPECTIVE}px) rotateX(${s.tilt.toFixed(2)}deg) rotateY(${(s.angle + 180).toFixed(2)}deg)`
      front.style.transform = f
      ;(front.style as any).webkitTransform = f
      back.style.transform = b
      ;(back.style as any).webkitTransform = b
    }
    front.style.opacity = String(reduced.current ? (c > 0 ? 1 : 0) : fo)
    back.style.opacity = String(reduced.current ? (c > 0 ? 0 : 1) : bo)
    front.style.setProperty('--shade', shade)
    back.style.setProperty('--shade', shade)
    const isBack = c < 0
    front.style.zIndex = isBack ? '1' : '2'
    back.style.zIndex = isBack ? '2' : '1'
    if (isBack !== flippedRef.current) {
      flippedRef.current = isBack
      setFlipped(isBack)
    }
  }, [])

  const stop = useCallback(() => {
    cancelAnimationFrame(st.current.raf)
    st.current.raf = 0
  }, [])

  const tick = useCallback(
    (now: number) => {
      const s = st.current
      const dt = Math.min(0.05, Math.max(0.001, (now - (s.last || now)) / 1000))
      s.last = now
      if (s.dragging) {
        s.raf = requestAnimationFrame(tick)
        return
      }
      if (s.target === null) {
        // momentum
        s.angle += s.vel * dt
        s.vel *= Math.exp(-2.1 * dt)
        s.tilt *= Math.exp(-6 * dt)
        if (Math.abs(s.vel) < 70) s.target = Math.round(s.angle / 180) * 180
      } else {
        const k = 1 - Math.exp(-7 * dt)
        s.angle += (s.target - s.angle) * k + s.vel * dt * 0.5
        s.vel *= Math.exp(-8 * dt)
        s.tilt *= Math.exp(-8 * dt)
        if (Math.abs(s.target - s.angle) < 0.15 && Math.abs(s.tilt) < 0.1) {
          s.angle = s.target
          s.tilt = 0
          s.vel = 0
          s.target = null
          paint()
          s.raf = 0
          return
        }
      }
      paint()
      s.raf = requestAnimationFrame(tick)
    },
    [paint],
  )

  const start = useCallback(() => {
    const s = st.current
    s.last = 0
    if (!s.raf) s.raf = requestAnimationFrame(tick)
  }, [tick])

  /** Animate to the other face (Flip button / F key). */
  const flip = useCallback(() => {
    const s = st.current
    const base = Math.round(s.angle / 180) * 180
    s.target = base + (Math.abs(s.angle - base) < 1 || s.vel >= 0 ? 180 : -180)
    s.vel = 0
    if (reduced.current) {
      s.angle = s.target
      s.target = null
      paint()
      return
    }
    start()
  }, [paint, start])

  // reset on card change / pause when hidden / cleanup
  useEffect(() => {
    const s = st.current
    stop()
    s.angle = 0
    s.tilt = 0
    s.vel = 0
    s.target = null
    flippedRef.current = false
    setFlipped(false)
    paint()
    const onVis = () => {
      if (document.hidden) stop()
      else if (s.vel || s.target !== null) start()
    }
    document.addEventListener('visibilitychange', onVis)
    return () => {
      document.removeEventListener('visibilitychange', onVis)
      stop()
    }
  }, [resetKey, paint, start, stop])

  // when side-by-side / live toggles, clear inline transforms so CSS layout takes over
  useEffect(() => {
    if (enabled) {
      paint()
      return
    }
    const root = rootRef.current
    if (!root) return
    stop()
    root.querySelectorAll<HTMLElement>('.face.front, .face.back').forEach((f) => {
      f.style.transform = ''
      ;(f.style as any).webkitTransform = ''
      f.style.opacity = ''
      f.style.zIndex = ''
      f.style.removeProperty('--shade')
    })
  }, [enabled, paint, stop])

  const onPointerDown = (e: RPointerEvent) => {
    if (!enabled || reduced.current) return
    if (e.pointerType === 'mouse' && e.button !== 0) return
    const s = st.current
    s.down = true
    s.dragging = false
    s.sx = e.clientX
    s.sy = e.clientY
    s.a0 = s.angle
    s.pid = e.pointerId
    s.samples = [{ t: performance.now(), a: s.angle }]
    s.suppressClick = false
  }

  const onPointerMove = (e: RPointerEvent) => {
    const s = st.current
    if (!s.down || e.pointerId !== s.pid) return
    const dx = e.clientX - s.sx
    const dy = e.clientY - s.sy
    if (!s.dragging) {
      if (Math.abs(dx) < 7 || Math.abs(dx) < Math.abs(dy) * 0.8) return
      s.dragging = true
      s.suppressClick = true
      s.target = null
      s.vel = 0
      s.a0 = s.angle
      s.sx = e.clientX
      s.sy = e.clientY
      try {
        ;(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId)
      } catch {
        /* synthetic pointer */
      }
      start()
    }
    const ddx = e.clientX - s.sx
    const ddy = e.clientY - s.sy
    s.angle = s.a0 + ddx * 0.55
    s.tilt = Math.max(-18, Math.min(18, -ddy * 0.12))
    const now = performance.now()
    s.samples.push({ t: now, a: s.angle })
    while (s.samples.length > 2 && now - s.samples[0].t > 90) s.samples.shift()
    paint()
  }

  const end = (e: RPointerEvent) => {
    const s = st.current
    if (!s.down || e.pointerId !== s.pid) return
    s.down = false
    if (!s.dragging) return
    s.dragging = false
    const sm = s.samples
    let v = 0
    if (sm.length >= 2) {
      const a = sm[0]
      const b = sm[sm.length - 1]
      const dt = (b.t - a.t) / 1000
      if (dt > 0.001 && performance.now() - b.t < 120) v = (b.a - a.a) / dt
    }
    s.vel = Math.max(-1500, Math.min(1500, v))
    s.target = Math.abs(s.vel) < 70 ? Math.round(s.angle / 180) * 180 : null
    window.setTimeout(() => (s.suppressClick = false), 60)
    start()
  }

  const onClickCapture = (e: React.MouseEvent) => {
    if (st.current.suppressClick) {
      e.preventDefault()
      e.stopPropagation()
    }
  }

  return {
    rootRef,
    flipped,
    flip,
    handlers: { onPointerDown, onPointerMove, onPointerUp: end, onPointerCancel: end, onClickCapture },
  }
}
