import { PLANES, type Plane } from './math4d'
import type { ShapeId } from './polytopes'

export type DragMode = '3d' | '4d'

export interface TessState {
  shape: ShapeId
  dragMode: DragMode
  autoPlanes: Plane[]
  speed: number
  paused: boolean
}

/** Tiny observable shared by the WebGL renderer (reads it every frame) and the React controls. */
export class TessController {
  state: TessState = {
    shape: 'tesseract',
    dragMode: '3d',
    autoPlanes: ['XY', 'XW', 'ZW'],
    speed: 1,
    paused: false,
  }
  /** bumped by reset() — the renderer compares it each frame */
  resetCount = 0
  matrixEl: HTMLElement | null = null
  stats = { fps: 0, dpr: 1, frames: 0, jsMs: 0 }
  private listeners = new Set<() => void>()

  set(patch: Partial<TessState>) {
    this.state = { ...this.state, ...patch }
    this.listeners.forEach((l) => l())
  }
  togglePlane(p: Plane) {
    const has = this.state.autoPlanes.includes(p)
    this.set({ autoPlanes: PLANES.filter((q) => (q === p ? !has : this.state.autoPlanes.includes(q))) })
  }
  reset() {
    this.resetCount++
  }
  subscribe = (l: () => void) => {
    this.listeners.add(l)
    return () => {
      this.listeners.delete(l)
    }
  }
  getSnapshot = () => this.state
}
