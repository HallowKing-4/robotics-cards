import { useEffect, useRef, useSyncExternalStore } from 'react'
import { PLANES, isFourD } from './math4d'
import { SHAPES, getPolytope } from './polytopes'
import type { TessController } from './controller'

export function TesseractControls({ ctl }: { ctl: TessController }) {
  const st = useSyncExternalStore(ctl.subscribe, ctl.getSnapshot)
  const mat = useRef<HTMLPreElement>(null)
  useEffect(() => {
    ctl.matrixEl = mat.current
    return () => {
      ctl.matrixEl = null
    }
  }, [ctl])
  const poly = getPolytope(st.shape)
  return (
    <div className="tess-controls">
      <div className="tc-row" role="group" aria-label="Shape">
        {SHAPES.map((id) => (
          <button key={id} type="button" className={`tc-chip${st.shape === id ? ' on' : ''}`} aria-pressed={st.shape === id} onClick={() => ctl.set({ shape: id })}>
            {getPolytope(id).name}
          </button>
        ))}
      </div>
      <p className="tc-counts" aria-live="polite">
        <b>{poly.name}</b> {poly.symbol} · {poly.counts.v} vertices · {poly.counts.e} edges · {poly.counts.f} {poly.id === 'tesseract' ? 'square' : 'triangular'} faces · {poly.counts.c} {poly.cellName}
      </p>

      <div className="tc-row" role="group" aria-label="One-finger drag mode">
        <span className="tc-label">One finger</span>
        <button type="button" className={`tc-chip${st.dragMode === '3d' ? ' on' : ''}`} aria-pressed={st.dragMode === '3d'} onClick={() => ctl.set({ dragMode: '3d' })}>
          3D spin
        </button>
        <button type="button" className={`tc-chip w${st.dragMode === '4d' ? ' on' : ''}`} aria-pressed={st.dragMode === '4d'} onClick={() => ctl.set({ dragMode: '4d' })}>
          4D spin
        </button>
      </div>
      <p className="tc-note">Two fingers always turn it through the 4th dimension: drag = XW / YW, pinch = ZW.</p>

      <div className="tc-row" role="group" aria-label="Auto-rotate planes">
        <span className="tc-label">Auto-rotate</span>
        {PLANES.map((p) => (
          <button key={p} type="button" className={`tc-chip plane${isFourD(p) ? ' w' : ''}${st.autoPlanes.includes(p) ? ' on' : ''}`} aria-pressed={st.autoPlanes.includes(p)} onClick={() => ctl.togglePlane(p)}>
            {p}
          </button>
        ))}
      </div>

      <div className="tc-row">
        <button type="button" className={`tc-chip${st.paused ? ' on' : ''}`} aria-pressed={st.paused} onClick={() => ctl.set({ paused: !st.paused })}>
          {st.paused ? '▶ Resume' : '⏸ Pause'}
        </button>
        <button type="button" className="tc-chip" onClick={() => ctl.reset()}>
          ↺ Reset
        </button>
        <label className="tc-speed">
          Speed
          <input type="range" min="0.1" max="2.5" step="0.05" value={st.speed} onChange={(e) => ctl.set({ speed: Number(e.target.value) })} aria-label="Auto-rotate speed" />
        </label>
      </div>

      <details className="tc-matrix">
        <summary>Live 4×4 rotation matrix (float64)</summary>
        <pre ref={mat} aria-hidden>
          …
        </pre>
      </details>
    </div>
  )
}
