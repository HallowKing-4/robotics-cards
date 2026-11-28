// Real 4D math, float64 throughout (JS numbers).
// A 4D orientation is a 4×4 orthogonal matrix R (row-major, Float64Array(16)).
// 4D has no rotation "axes": rotations happen in planes. There are C(4,2) = 6 of them.

export type Vec4 = [number, number, number, number]

export const PLANES = ['XY', 'XZ', 'YZ', 'XW', 'YW', 'ZW'] as const
export type Plane = (typeof PLANES)[number]

const AXES: Record<Plane, [number, number]> = {
  XY: [0, 1],
  XZ: [0, 2],
  YZ: [1, 2],
  XW: [0, 3],
  YW: [1, 3],
  ZW: [2, 3],
}

export const isFourD = (p: Plane) => p.includes('W')

export function identity4(): Float64Array {
  const m = new Float64Array(16)
  m[0] = m[5] = m[10] = m[15] = 1
  return m
}

/** R ← G(plane, angle) · R : a Givens rotation in `plane`, applied after the current orientation. */
export function rotate(R: Float64Array, plane: Plane, angle: number): void {
  const [i, j] = AXES[plane]
  const c = Math.cos(angle)
  const s = Math.sin(angle)
  for (let k = 0; k < 4; k++) {
    const a = R[i * 4 + k]
    const b = R[j * 4 + k]
    R[i * 4 + k] = c * a - s * b
    R[j * 4 + k] = s * a + c * b
  }
}

/** Modified Gram–Schmidt on the rows: removes accumulated floating-point drift. */
export function orthonormalize(R: Float64Array): void {
  for (let r = 0; r < 4; r++) {
    for (let p = 0; p < r; p++) {
      let dot = 0
      for (let k = 0; k < 4; k++) dot += R[r * 4 + k] * R[p * 4 + k]
      for (let k = 0; k < 4; k++) R[r * 4 + k] -= dot * R[p * 4 + k]
    }
    let n = 0
    for (let k = 0; k < 4; k++) n += R[r * 4 + k] * R[r * 4 + k]
    n = Math.sqrt(n) || 1
    for (let k = 0; k < 4; k++) R[r * 4 + k] /= n
  }
}

/** max |RᵀR − I| — how far R is from a true rotation. */
export function orthoError(R: Float64Array): number {
  let e = 0
  for (let i = 0; i < 4; i++)
    for (let j = 0; j < 4; j++) {
      let d = 0
      for (let k = 0; k < 4; k++) d += R[k * 4 + i] * R[k * 4 + j]
      e = Math.max(e, Math.abs(d - (i === j ? 1 : 0)))
    }
  return e
}

export function det4(R: Float64Array): number {
  // Laplace expansion along the first row via 3×3 minors.
  const m = (r: number[], c: number[]) =>
    R[r[0] * 4 + c[0]] * (R[r[1] * 4 + c[1]] * R[r[2] * 4 + c[2]] - R[r[1] * 4 + c[2]] * R[r[2] * 4 + c[1]]) -
    R[r[0] * 4 + c[1]] * (R[r[1] * 4 + c[0]] * R[r[2] * 4 + c[2]] - R[r[1] * 4 + c[2]] * R[r[2] * 4 + c[0]]) +
    R[r[0] * 4 + c[2]] * (R[r[1] * 4 + c[0]] * R[r[2] * 4 + c[1]] - R[r[1] * 4 + c[1]] * R[r[2] * 4 + c[0]])
  let d = 0
  for (let c = 0; c < 4; c++) {
    const cols = [0, 1, 2, 3].filter((x) => x !== c)
    d += (c % 2 ? -1 : 1) * R[c] * m([1, 2, 3], cols)
  }
  return d
}

export function apply(R: Float64Array, v: Vec4, out: Vec4): Vec4 {
  for (let r = 0; r < 4; r++) out[r] = R[r * 4] * v[0] + R[r * 4 + 1] * v[1] + R[r * 4 + 2] * v[2] + R[r * 4 + 3] * v[3]
  return out
}

export const D4 = 4.2 // distance of the 4D "eye" from the origin along W
export const D3 = 8 // distance of the 3D camera from the origin along Z

export interface Projected {
  x: number // screen units (y up), roughly within ±3
  y: number
  z3: number // depth in 3D after the 4D→3D step (towards the viewer is +)
  w: number // rotated 4D W coordinate (kept for colour)
}

/**
 * 4D → 3D perspective: points with larger W are nearer the 4D eye and get bigger,
 * x3 = x · D4 / (D4 − w), the exact analogue of the usual 3D → 2D divide.
 * Then 3D → 2D the same way with z: x2 = x3 · D3 / (D3 − z3).
 */
export function project(v: Vec4, out: Projected): Projected {
  const f4 = D4 / (D4 - v[3])
  const x3 = v[0] * f4
  const y3 = v[1] * f4
  const z3 = v[2] * f4
  const f3 = D3 / (D3 - z3)
  out.x = x3 * f3
  out.y = y3 * f3
  out.z3 = z3
  out.w = v[3]
  return out
}
