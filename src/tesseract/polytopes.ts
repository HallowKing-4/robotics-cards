import type { Vec4 } from './math4d'

export type ShapeId = 'tesseract' | 'cell16' | 'cell24'

export interface Polytope {
  id: ShapeId
  name: string
  symbol: string
  vertices: Vec4[]
  edges: [number, number][]
  faces: number[][] // polygons as vertex index loops (squares or triangles)
  counts: { v: number; e: number; f: number; c: number }
  cellName: string
  faceAlpha: number
}

const R = 1.8 // every shape is scaled to this circumradius so they share one camera

function trianglesFrom(n: number, edges: [number, number][]): number[][] {
  const adj = Array.from({ length: n }, () => new Set<number>())
  for (const [a, b] of edges) {
    adj[a].add(b)
    adj[b].add(a)
  }
  const tris: number[][] = []
  for (let a = 0; a < n; a++)
    for (const b of adj[a])
      if (b > a) for (const c of adj[b]) if (c > b && adj[a].has(c)) tris.push([a, b, c])
  return tris
}

function tesseract(): Polytope {
  const s = R / 2
  const vertices: Vec4[] = []
  for (let i = 0; i < 16; i++) vertices.push([(i & 1 ? s : -s) * 1, (i & 2 ? s : -s) * 1, (i & 4 ? s : -s) * 1, (i & 8 ? s : -s) * 1])
  const edges: [number, number][] = []
  for (let i = 0; i < 16; i++) for (let b = 0; b < 4; b++) if (!(i & (1 << b))) edges.push([i, i | (1 << b)])
  const faces: number[][] = []
  for (let a = 0; a < 4; a++)
    for (let b = a + 1; b < 4; b++)
      for (let i = 0; i < 16; i++) {
        if (i & (1 << a) || i & (1 << b)) continue
        faces.push([i, i | (1 << a), i | (1 << a) | (1 << b), i | (1 << b)])
      }
  return { id: 'tesseract', name: 'Tesseract', symbol: '{4,3,3}', vertices, edges, faces, counts: { v: 16, e: 32, f: 24, c: 8 }, cellName: 'cubes', faceAlpha: 0.075 }
}

function cell16(): Polytope {
  const vertices: Vec4[] = []
  for (let k = 0; k < 4; k++)
    for (const sg of [1, -1]) {
      const v: Vec4 = [0, 0, 0, 0]
      v[k] = sg * R
      vertices.push(v)
    }
  const edges: [number, number][] = []
  for (let a = 0; a < 8; a++) for (let b = a + 1; b < 8; b++) if (!(a >> 1 === b >> 1)) edges.push([a, b])
  return { id: 'cell16', name: '16-cell', symbol: '{3,3,4}', vertices, edges, faces: trianglesFrom(8, edges), counts: { v: 8, e: 24, f: 32, c: 16 }, cellName: 'tetrahedra', faceAlpha: 0.07 }
}

function cell24(): Polytope {
  const s = R / Math.SQRT2
  const vertices: Vec4[] = []
  for (let i = 0; i < 4; i++)
    for (let j = i + 1; j < 4; j++)
      for (const si of [1, -1])
        for (const sj of [1, -1]) {
          const v: Vec4 = [0, 0, 0, 0]
          v[i] = si * s
          v[j] = sj * s
          vertices.push(v)
        }
  const edges: [number, number][] = []
  const e2 = 2 * s * s
  for (let a = 0; a < vertices.length; a++)
    for (let b = a + 1; b < vertices.length; b++) {
      let d = 0
      for (let k = 0; k < 4; k++) d += (vertices[a][k] - vertices[b][k]) ** 2
      if (Math.abs(d - e2) < 1e-9) edges.push([a, b])
    }
  return { id: 'cell24', name: '24-cell', symbol: '{3,4,3}', vertices, edges, faces: trianglesFrom(vertices.length, edges), counts: { v: 24, e: 96, f: 96, c: 24 }, cellName: 'octahedra', faceAlpha: 0.028 }
}

const cache: Partial<Record<ShapeId, Polytope>> = {}
export function getPolytope(id: ShapeId): Polytope {
  return (cache[id] ??= id === 'tesseract' ? tesseract() : id === 'cell16' ? cell16() : cell24())
}
export const SHAPES: ShapeId[] = ['tesseract', 'cell16', 'cell24']
