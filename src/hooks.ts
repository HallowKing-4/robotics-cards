import { useCallback, useRef } from 'react'
import type { CSSProperties, PointerEvent } from 'react'

/** Pointer-driven tilt + holographic shine. Writes CSS variables directly (no re-render).
 *  Touch/pen taps are ignored so a press is not turned into a tilt (which on iOS can
 *  move the target under the finger and cancel the click / flip). */
export function useTilt<T extends HTMLElement>(max = 12) {
  const ref = useRef<T>(null)
  const frame = useRef(0)

  const set = useCallback((vars: Record<string, string>) => {
    const el = ref.current
    if (!el) return
    cancelAnimationFrame(frame.current)
    frame.current = requestAnimationFrame(() => {
      for (const k in vars) el.style.setProperty(k, vars[k])
    })
  }, [])

  const onPointerMove = useCallback(
    (e: PointerEvent<T>) => {
      if (e.pointerType !== 'mouse') return
      const el = ref.current
      if (!el) return
      const r = el.getBoundingClientRect()
      const px = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width))
      const py = Math.min(1, Math.max(0, (e.clientY - r.top) / r.height))
      set({
        '--mx': `${px * 100}%`,
        '--my': `${py * 100}%`,
        '--rx': `${(0.5 - py) * max}deg`,
        '--ry': `${(px - 0.5) * max}deg`,
        '--o': '1',
        '--bgx': `${30 + px * 40}%`,
        '--bgy': `${30 + py * 40}%`,
      })
    },
    [max, set],
  )
  const reset = useCallback(() => {
    set({ '--rx': '0deg', '--ry': '0deg', '--o': '0', '--mx': '50%', '--my': '50%', '--bgx': '50%', '--bgy': '50%' })
  }, [set])

  const handlers = { onPointerMove, onPointerLeave: reset, onPointerCancel: reset }
  const style = { '--rx': '0deg', '--ry': '0deg', '--mx': '50%', '--my': '50%', '--o': '0', '--bgx': '50%', '--bgy': '50%' } as CSSProperties
  return { ref, handlers, style }
}
