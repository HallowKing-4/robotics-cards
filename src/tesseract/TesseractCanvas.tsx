import { useEffect, useRef, useState, useSyncExternalStore } from 'react'
import { apply, identity4, orthoError, det4, orthonormalize, project, rotate, PLANES, type Plane, type Projected, type Vec4 } from './math4d'
import { getPolytope } from './polytopes'
import type { TessController } from './controller'
import { TesseractStatic } from './TesseractStatic'

const NOBG = typeof location !== 'undefined' && location.search.includes('tessnobg')
const SEG = 8 // each edge is drawn as SEG pieces, each projected from the 4D line
const MAX_EDGES = 96
const DUST = 64

const RATE: Record<Plane, number> = { XY: 0.22, XZ: 0.3, YZ: 0.18, XW: 0.42, YW: 0.34, ZW: 0.38 }

const HSV = `vec3 hsv(float h,float s,float v){vec3 k=vec3(1.,2./3.,1./3.);vec3 p=abs(fract(h+k)*6.-3.);return v*mix(vec3(1.),clamp(p-1.,0.,1.),s);}
float hueOf(float t){return 0.80-0.74*clamp(t,0.,1.);}`

const BG_VS = `attribute vec2 p;varying vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0.,1.);}`
const BG_FS = `#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
varying vec2 uv;uniform vec2 uRes;uniform float uT;uniform vec2 uRot;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float stars(vec2 p,float sc,float th){vec2 g=p*sc;vec2 id=floor(g);vec2 f=fract(g)-.5;float r=h21(id);float on=step(th,r);vec2 o=(vec2(h21(id+7.),h21(id+13.))-.5)*.6;float d=length(f-o);float tw=.6+.4*sin(uT*(1.5+r*3.)+r*40.);return on*smoothstep(.07,.0,d)*tw;}
void main(){
  vec2 q=(uv-.5)*vec2(uRes.x/uRes.y,1.);
  vec2 par=uRot*.05;
  float n=vn(q*2.2+par*1.5+uT*.01)*.55+vn(q*4.5-par*2.5-uT*.015)*.3;
  vec3 nebA=vec3(.36,.10,.62), nebB=vec3(.04,.30,.55);
  vec3 col=vec3(.012,.014,.04)+mix(nebB,nebA,vn(q*1.3+3.))*n*n*.55;
  col+=vec3(.05,.08,.2)*smoothstep(.9,.0,length(q))*.7;
  float s=stars(q+par,16.,.86)*.9+stars(q+par*2.,34.,.9)*.6+stars(q-par,9.,.93);
  col+=vec3(.75,.85,1.)*s;
  col*=smoothstep(1.25,.35,length(uv-.5)*1.7);
  gl_FragColor=vec4(col,1.);
}`

const LINE_VS = `attribute vec2 aPos;attribute vec3 aMisc;varying float vS;varying float vW;varying float vA;
void main(){vS=aMisc.x;vW=aMisc.y;vA=aMisc.z;gl_Position=vec4(aPos,0.,1.);}`
const LINE_FS = `precision mediump float;varying float vS;varying float vW;varying float vA;
${HSV}
void main(){
  float s2=vS*vS;
  float core=exp(-s2*40.);
  float halo=exp(-s2*7.5)*.5;
  vec3 c=hsv(hueOf(vW),.88,1.);
  vec3 col=c*(halo*1.1+core*1.25)+vec3(1.)*core*.6;
  gl_FragColor=vec4(col*vA,1.);
}`

const TRI_VS = `attribute vec2 aPos;attribute vec2 aMisc;varying float vW;varying float vA;
void main(){vW=aMisc.x;vA=aMisc.y;gl_Position=vec4(aPos,0.,1.);}`
const TRI_FS = `precision mediump float;varying float vW;varying float vA;
${HSV}
void main(){gl_FragColor=vec4(hsv(hueOf(vW),.8,1.)*vA,1.);}`

const PT_VS = `attribute vec2 aPos;attribute vec3 aMisc;attribute float aPh;uniform float uDpr;varying float vW;varying float vPh;varying float vA;
void main(){vW=aMisc.y;vPh=aPh;vA=aMisc.z;gl_PointSize=aMisc.x*uDpr;gl_Position=vec4(aPos,0.,1.);}`
const PT_FS = `precision mediump float;varying float vW;varying float vPh;varying float vA;uniform float uT;
${HSV}
void main(){
  vec2 u=gl_PointCoord*2.-1.;
  float r2=dot(u,u);
  if(r2>1.)discard;
  float tw=.65+.35*sin(uT*3.2+vPh*6.283);
  float core=exp(-r2*26.);
  float glow=exp(-r2*5.5);
  float cross=(exp(-abs(u.x)*22.)*exp(-abs(u.y)*3.2)+exp(-abs(u.y)*22.)*exp(-abs(u.x)*3.2));
  vec3 c=hsv(hueOf(vW),.7,1.);
  vec3 col=c*(glow*.75+cross*.9*tw)+vec3(1.)*core*1.1;
  gl_FragColor=vec4(col*vA*mix(.8,1.,tw)*(1.-r2*.3),1.);
}`

const DUST_VS = `attribute vec4 aSeed;uniform float uT;uniform float uDpr;uniform vec2 uRot;uniform vec2 uRes;varying float vA;varying float vH;
void main(){
  float t=uT*aSeed.z*.02+aSeed.w;
  vec2 p=vec2(fract(aSeed.x+t*.35+uRot.x*aSeed.z*.03)*2.-1.,fract(aSeed.y+t+uRot.y*aSeed.z*.03)*2.-1.);
  vA=(.25+.5*aSeed.z)*(.6+.4*sin(uT*1.4+aSeed.w*30.))*smoothstep(1.,.8,abs(p.y));
  vH=aSeed.w;
  gl_PointSize=(1.4+aSeed.z*3.)*uDpr;
  gl_Position=vec4(p,0.,1.);
}`
const DUST_FS = `precision mediump float;varying float vA;varying float vH;
${HSV}
void main(){vec2 u=gl_PointCoord*2.-1.;float r2=dot(u,u);if(r2>1.)discard;gl_FragColor=vec4(hsv(.5+vH*.4,.5,1.)*exp(-r2*3.)*vA,1.);}`

function compile(gl: WebGLRenderingContext, type: number, src: string) {
  const sh = gl.createShader(type)!
  gl.shaderSource(sh, src)
  gl.compileShader(sh)
  if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh) ?? 'shader error')
  return sh
}
function program(gl: WebGLRenderingContext, vs: string, fs: string) {
  const p = gl.createProgram()!
  gl.attachShader(p, compile(gl, gl.VERTEX_SHADER, vs))
  gl.attachShader(p, compile(gl, gl.FRAGMENT_SHADER, fs))
  gl.linkProgram(p)
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) ?? 'link error')
  return p
}

export function TesseractCanvas({ ctl, active }: { ctl: TessController; active: boolean }) {
  const canvasRef = useRef<HTMLCanvasElement>(null)
  const activeRef = useRef(active)
  const [failed, setFailed] = useState(false)
  const st = useSyncExternalStore(ctl.subscribe, ctl.getSnapshot)
  activeRef.current = active

  useEffect(() => {
    const canvas = canvasRef.current
    if (!canvas) return
    let gl: WebGLRenderingContext | null = null
    try {
      gl = (canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power', preserveDrawingBuffer: false }) ??
        canvas.getContext('experimental-webgl')) as WebGLRenderingContext | null
    } catch {
      gl = null
    }
    if (!gl) {
      setFailed(true)
      return
    }
    let g = gl

    // ---------- GL resources (re-created after a context restore) ----------
    let progs: Record<string, WebGLProgram> = {}
    let bufs: Record<string, WebGLBuffer> = {}
    let idxBuf: WebGLBuffer
    const lineData = new Float32Array(MAX_EDGES * (SEG + 1) * 2 * 5)
    const lineIdx = new Uint16Array(MAX_EDGES * SEG * 6)
    for (let e = 0; e < MAX_EDGES; e++)
      for (let s = 0; s < SEG; s++) {
        const a = (e * (SEG + 1) + s) * 2
        const b = a + 2
        lineIdx.set([a, a + 1, b, a + 1, b + 1, b], (e * SEG + s) * 6)
      }
    const triData = new Float32Array(96 * 3 * 4)
    const ptData = new Float32Array(24 * 6)
    const dustData = new Float32Array(DUST * 4)
    for (let i = 0; i < DUST; i++) dustData.set([Math.random(), Math.random(), Math.random(), Math.random()], i * 4)

    function init() {
      progs = {
        bg: program(g, BG_VS, BG_FS),
        line: program(g, LINE_VS, LINE_FS),
        tri: program(g, TRI_VS, TRI_FS),
        pt: program(g, PT_VS, PT_FS),
        dust: program(g, DUST_VS, DUST_FS),
      }
      const mk = (name: string, data: ArrayBufferView | null, usage: number, size?: number) => {
        const b = g.createBuffer()!
        g.bindBuffer(g.ARRAY_BUFFER, b)
        if (data) g.bufferData(g.ARRAY_BUFFER, data, usage)
        else g.bufferData(g.ARRAY_BUFFER, size!, usage)
        bufs[name] = b
      }
      mk('bg', new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW)
      mk('line', null, g.DYNAMIC_DRAW, lineData.byteLength)
      mk('tri', null, g.DYNAMIC_DRAW, triData.byteLength)
      mk('pt', null, g.DYNAMIC_DRAW, ptData.byteLength)
      mk('dust', dustData, g.STATIC_DRAW)
      idxBuf = g.createBuffer()!
      g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, idxBuf)
      g.bufferData(g.ELEMENT_ARRAY_BUFFER, lineIdx, g.STATIC_DRAW)
    }
    try {
      init()
    } catch {
      setFailed(true)
      return
    }

    // ---------- state ----------
    let R = identity4()
    const vel: Record<Plane, number> = { XY: 0, XZ: 0, YZ: 0, XW: 0, YW: 0, ZW: 0 }
    let lastInteract = -1e9
    let autoGain = 0
    let dpr = Math.min(window.devicePixelRatio || 1, 2)
    ctl.stats.dpr = dpr
    let cssW = 300
    let cssH = 300
    let fitScale = 1
    let raf = 0
    let running = false
    let visible = true
    let last = 0
    let t0 = performance.now()
    let ema = 1 / 60
    let slow = 0
    let frames = 0
    let fpsFrames = 0
    let fpsT = performance.now()
    let matT = 0
    let seenReset = ctl.resetCount
    const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ?? false
    const proj: Projected = { x: 0, y: 0, z3: 0, w: 0 }
    const tmp: Vec4 = [0, 0, 0, 0]
    let pv: { x: number; y: number; z: number; w: number }[] = []

    const resize = () => {
      const r = canvas.getBoundingClientRect()
      cssW = Math.max(40, r.width)
      cssH = Math.max(40, r.height)
      canvas.width = Math.round(cssW * dpr)
      canvas.height = Math.round(cssH * dpr)
      g.viewport(0, 0, canvas.width, canvas.height)
    }
    resize()
    const ro = new ResizeObserver(resize)
    ro.observe(canvas)

    // ---------- pointer interaction ----------
    const ptrs = new Map<number, { x: number; y: number }>()
    let pinch = 0
    const K = 0.0085
    const kick = (plane: Plane, angle: number, dt: number) => {
      rotate(R, plane, angle)
      vel[plane] = vel[plane] * 0.6 + (angle / Math.max(dt, 0.008)) * 0.4
    }
    let lastMoveT = 0
    const onDown = (e: PointerEvent) => {
      try {
        canvas.setPointerCapture(e.pointerId)
      } catch {
        /* synthetic / already-released pointer */
      }
      ptrs.set(e.pointerId, { x: e.clientX, y: e.clientY })
      lastInteract = performance.now()
      for (const p of PLANES) vel[p] = 0
      if (ptrs.size === 2) {
        const [a, b] = [...ptrs.values()]
        pinch = Math.hypot(a.x - b.x, a.y - b.y)
      }
      lastMoveT = performance.now()
      e.preventDefault()
    }
    const onMove = (e: PointerEvent) => {
      const p = ptrs.get(e.pointerId)
      if (!p) return
      const now = performance.now()
      const dt = Math.min(0.1, (now - lastMoveT) / 1000)
      lastMoveT = now
      const dx = e.clientX - p.x
      const dy = e.clientY - p.y
      p.x = e.clientX
      p.y = e.clientY
      lastInteract = now
      if (ptrs.size >= 2) {
        // two fingers: rotate through the 4th dimension. Midpoint drag → XW / YW, pinch → ZW.
        const [a, b] = [...ptrs.values()]
        const dist = Math.hypot(a.x - b.x, a.y - b.y)
        const mdx = dx / 2
        const mdy = dy / 2
        kick('XW', -mdx * K * 1.2, dt)
        kick('YW', mdy * K * 1.2, dt)
        if (pinch) kick('ZW', (dist - pinch) * K * 0.9, dt)
        pinch = dist
      } else if (ctl.state.dragMode === '4d' || e.shiftKey) {
        kick('XW', -dx * K * 1.2, dt)
        kick('YW', dy * K * 1.2, dt)
      } else {
        kick('XZ', -dx * K, dt)
        kick('YZ', dy * K, dt)
      }
      e.preventDefault()
    }
    const onUp = (e: PointerEvent) => {
      ptrs.delete(e.pointerId)
      pinch = 0
      lastInteract = performance.now()
    }
    canvas.addEventListener('pointerdown', onDown)
    canvas.addEventListener('pointermove', onMove)
    canvas.addEventListener('pointerup', onUp)
    canvas.addEventListener('pointercancel', onUp)

    // ---------- frame ----------
    const attrib = (prog: WebGLProgram, name: string, size: number, stride: number, offset: number) => {
      const loc = g.getAttribLocation(prog, name)
      if (loc < 0) return
      g.enableVertexAttribArray(loc)
      g.vertexAttribPointer(loc, size, g.FLOAT, false, stride * 4, offset * 4)
    }
    const toClipX = (x: number) => (x / cssW) * 2 - 1
    const toClipY = (y: number) => 1 - (y / cssH) * 2

    const frame = (now: number) => {
      raf = 0
      if (!running) return
      const jsStart = performance.now()
      const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000))
      last = now
      const T = (now - t0) / 1000
      const st = ctl.state

      if (ctl.resetCount !== seenReset) {
        seenReset = ctl.resetCount
        R = identity4()
        for (const p of PLANES) vel[p] = 0
      }

      // auto-rotation fades in when idle, out while touching
      const idle = ptrs.size === 0 && now - lastInteract > 1600 && !st.paused && !reduce
      autoGain += ((idle ? 1 : 0) - autoGain) * (1 - Math.exp(-dt * 2.2))
      if (autoGain > 0.002) for (const p of st.autoPlanes) rotate(R, p, RATE[p] * st.speed * autoGain * dt)
      if (ptrs.size === 0) {
        const decay = Math.exp(-dt * 2.6)
        for (const p of PLANES) {
          if (Math.abs(vel[p]) > 1e-4) {
            rotate(R, p, vel[p] * dt)
            vel[p] *= decay
          }
        }
      }
      if (++frames % 90 === 0) orthonormalize(R)

      // ---- 4D math (float64) ----
      const poly = getPolytope(st.shape)
      const nV = poly.vertices.length
      while (pv.length < nV) pv.push({ x: 0, y: 0, z: 0, w: 0 })
      let ext = 0.001
      const rot: Vec4[] = []
      for (let i = 0; i < nV; i++) {
        const v = apply(R, poly.vertices[i], [0, 0, 0, 0])
        rot.push(v)
        project(v, proj)
        pv[i].x = proj.x
        pv[i].y = proj.y
        pv[i].z = proj.z3
        pv[i].w = v[3]
        ext = Math.max(ext, Math.abs(proj.x), Math.abs(proj.y))
      }
      const base = (Math.min(cssW, cssH) * 0.5) / 2.35
      const target = Math.min(base, (Math.min(cssW, cssH) * 0.43) / ext)
      fitScale += (target - fitScale) * (1 - Math.exp(-dt * 3))
      const sc = fitScale
      const cx = cssW / 2
      const cy = cssH / 2
      const wNorm = (w: number) => (w / 1.8 + 1) / 2
      const depthK = (z3: number) => 0.62 + 0.38 * Math.min(1, Math.max(0, (z3 + 3.2) / 6.4))

      // lines (each edge: SEG pieces, endpoints projected from the 4D segment)
      let nLine = 0
      const hwBase = Math.max(7, Math.min(cssW, cssH) * 0.036)
      for (let ei = 0; ei < poly.edges.length; ei++) {
        const [ia, ib] = poly.edges[ei]
        const A = rot[ia]
        const B = rot[ib]
        // screen direction of the edge
        project(A, proj)
        const ax = cx + proj.x * sc
        const ay = cy - proj.y * sc
        project(B, proj)
        const bx = cx + proj.x * sc
        const by = cy - proj.y * sc
        let dx = bx - ax
        let dy = by - ay
        const len = Math.hypot(dx, dy) || 1
        dx /= len
        dy /= len
        const nx = -dy
        const ny = dx
        for (let s = 0; s <= SEG; s++) {
          const u = s / SEG
          tmp[0] = A[0] + (B[0] - A[0]) * u
          tmp[1] = A[1] + (B[1] - A[1]) * u
          tmp[2] = A[2] + (B[2] - A[2]) * u
          tmp[3] = A[3] + (B[3] - A[3]) * u
          project(tmp, proj)
          const px = cx + proj.x * sc
          const py = cy - proj.y * sc
          const dk = depthK(proj.z3)
          const wn = wNorm(tmp[3])
          const hw = hwBase * (0.55 + 0.75 * dk) * (0.8 + 0.4 * wn)
          const bri = dk * (0.6 + 0.4 * wn)
          const o = (nLine * (SEG + 1) + s) * 10
          lineData[o] = toClipX(px + nx * hw)
          lineData[o + 1] = toClipY(py + ny * hw)
          lineData[o + 2] = -1
          lineData[o + 3] = wn
          lineData[o + 4] = bri
          lineData[o + 5] = toClipX(px - nx * hw)
          lineData[o + 6] = toClipY(py - ny * hw)
          lineData[o + 7] = 1
          lineData[o + 8] = wn
          lineData[o + 9] = bri
        }
        nLine++
      }

      // faces
      let nTri = 0
      const emit = (i: number, j: number, k: number) => {
        const o = nTri * 12
        for (const [n, idx] of [i, j, k].entries()) {
          const p = pv[idx]
          triData[o + n * 4] = toClipX(cx + p.x * sc)
          triData[o + n * 4 + 1] = toClipY(cy - p.y * sc)
          triData[o + n * 4 + 2] = wNorm(p.w)
          triData[o + n * 4 + 3] = poly.faceAlpha * depthK(p.z)
        }
        nTri++
      }
      for (const f of poly.faces) {
        emit(f[0], f[1], f[2])
        if (f.length === 4) emit(f[0], f[2], f[3])
      }

      // vertex sparkles
      for (let i = 0; i < nV; i++) {
        const p = pv[i]
        const dk = depthK(p.z)
        const wn = wNorm(p.w)
        const o = i * 6
        ptData[o] = toClipX(cx + p.x * sc)
        ptData[o + 1] = toClipY(cy - p.y * sc)
        ptData[o + 2] = (nV > 16 ? 15 : 20) * (0.55 + 0.7 * dk) * (Math.min(cssW, cssH) / 300) + 6
        ptData[o + 3] = wn
        ptData[o + 4] = dk
        ptData[o + 5] = (i * 0.37) % 1
      }

      // ---- draw ----
      g.disable(g.DEPTH_TEST)
      g.disable(g.BLEND)
      g.useProgram(progs.bg)
      g.bindBuffer(g.ARRAY_BUFFER, bufs.bg)
      attrib(progs.bg, 'p', 2, 2, 0)
      g.uniform2f(g.getUniformLocation(progs.bg, 'uRes'), cssW, cssH)
      g.uniform1f(g.getUniformLocation(progs.bg, 'uT'), T)
      const rx = R[3 * 4 + 0] + R[0 * 4 + 3]
      const ry = R[3 * 4 + 1] + R[1 * 4 + 3]
      g.uniform2f(g.getUniformLocation(progs.bg, 'uRot'), rx, ry)
      if (!NOBG) g.drawArrays(g.TRIANGLES, 0, 3)

      g.enable(g.BLEND)
      g.blendFunc(g.ONE, g.ONE)

      // dust
      g.useProgram(progs.dust)
      g.bindBuffer(g.ARRAY_BUFFER, bufs.dust)
      attrib(progs.dust, 'aSeed', 4, 4, 0)
      g.uniform1f(g.getUniformLocation(progs.dust, 'uT'), T)
      g.uniform1f(g.getUniformLocation(progs.dust, 'uDpr'), dpr)
      g.uniform2f(g.getUniformLocation(progs.dust, 'uRot'), rx, ry)
      g.uniform2f(g.getUniformLocation(progs.dust, 'uRes'), cssW, cssH)
      g.drawArrays(g.POINTS, 0, DUST)

      // faces
      g.useProgram(progs.tri)
      g.bindBuffer(g.ARRAY_BUFFER, bufs.tri)
      g.bufferSubData(g.ARRAY_BUFFER, 0, triData.subarray(0, nTri * 12))
      attrib(progs.tri, 'aPos', 2, 4, 0)
      attrib(progs.tri, 'aMisc', 2, 4, 2)
      g.drawArrays(g.TRIANGLES, 0, nTri * 3)

      // lines
      g.useProgram(progs.line)
      g.bindBuffer(g.ARRAY_BUFFER, bufs.line)
      g.bufferSubData(g.ARRAY_BUFFER, 0, lineData.subarray(0, nLine * (SEG + 1) * 10))
      attrib(progs.line, 'aPos', 2, 5, 0)
      attrib(progs.line, 'aMisc', 3, 5, 2)
      g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, idxBuf)
      g.drawElements(g.TRIANGLES, nLine * SEG * 6, g.UNSIGNED_SHORT, 0)

      // sparkles
      g.useProgram(progs.pt)
      g.bindBuffer(g.ARRAY_BUFFER, bufs.pt)
      g.bufferSubData(g.ARRAY_BUFFER, 0, ptData.subarray(0, nV * 6))
      attrib(progs.pt, 'aPos', 2, 6, 0)
      attrib(progs.pt, 'aMisc', 3, 6, 2)
      attrib(progs.pt, 'aPh', 1, 6, 5)
      g.uniform1f(g.getUniformLocation(progs.pt, 'uDpr'), dpr)
      g.uniform1f(g.getUniformLocation(progs.pt, 'uT'), T)
      g.drawArrays(g.POINTS, 0, nV)

      ctl.stats.jsMs += (performance.now() - jsStart - ctl.stats.jsMs) * 0.1
      // ---- perf bookkeeping: adapt resolution if the device struggles ----
      ema += (dt - ema) * 0.08
      slow = ema > 0.026 ? slow + 1 : Math.max(0, slow - 1)
      if (slow > 45 && dpr > 1) {
        dpr = Math.max(1, dpr - 0.25)
        ctl.stats.dpr = dpr
        slow = 0
        resize()
      }
      fpsFrames++
      if (now - fpsT > 1000) {
        ctl.stats.fps = Math.round((fpsFrames * 1000) / (now - fpsT))
        ctl.stats.frames += fpsFrames
        canvas.dataset.fps = String(ctl.stats.fps)
        canvas.dataset.dpr = dpr.toFixed(2)
        canvas.dataset.js = ctl.stats.jsMs.toFixed(2)
        fpsT = now
        fpsFrames = 0
      }
      // live matrix readout (float64), ~7 Hz, written straight to the DOM
      if (ctl.matrixEl && now - matT > 140) {
        matT = now
        const f = (v: number) => (v < 0 ? '' : ' ') + v.toFixed(3)
        let s = ''
        for (let r = 0; r < 4; r++) s += `${f(R[r * 4])} ${f(R[r * 4 + 1])} ${f(R[r * 4 + 2])} ${f(R[r * 4 + 3])}\n`
        const err = orthoError(R)
        s += `det R = ${det4(R).toFixed(12)}   |RᵀR−I| = ${err.toExponential(1)}`
        ctl.matrixEl.textContent = s
      }
      raf = requestAnimationFrame(frame)
    }

    const shouldRun = () => activeRef.current && visible && !document.hidden
    const sync = () => {
      const want = shouldRun()
      if (want && !running) {
        running = true
        last = performance.now()
        raf = requestAnimationFrame(frame)
      } else if (!want && running) {
        running = false
        if (raf) cancelAnimationFrame(raf)
        raf = 0
      }
    }
    // react to `active` flips (card flipped to its back) without re-running this effect
    const poll = window.setInterval(sync, 250)
    const io = new IntersectionObserver((es) => {
      visible = es[es.length - 1].isIntersecting
      sync()
    })
    io.observe(canvas)
    document.addEventListener('visibilitychange', sync)
    sync()

    const onLost = (e: Event) => {
      e.preventDefault()
      running = false
      if (raf) cancelAnimationFrame(raf)
      raf = 0
    }
    const onRestored = () => {
      g = canvas.getContext('webgl') as WebGLRenderingContext
      init()
      resize()
      sync()
    }
    canvas.addEventListener('webglcontextlost', onLost)
    canvas.addEventListener('webglcontextrestored', onRestored)

    return () => {
      running = false
      if (raf) cancelAnimationFrame(raf)
      window.clearInterval(poll)
      io.disconnect()
      ro.disconnect()
      document.removeEventListener('visibilitychange', sync)
      canvas.removeEventListener('pointerdown', onDown)
      canvas.removeEventListener('pointermove', onMove)
      canvas.removeEventListener('pointerup', onUp)
      canvas.removeEventListener('pointercancel', onUp)
      canvas.removeEventListener('webglcontextlost', onLost)
      canvas.removeEventListener('webglcontextrestored', onRestored)
      g.getExtension('WEBGL_lose_context')?.loseContext()
    }
  }, [ctl])

  if (failed) {
    return (
      <div className="tess-fallback">
        <TesseractStatic />
        <p>WebGL isn't available here, so this is a still frame of the tesseract.</p>
      </div>
    )
  }
  return (
    <div className="tess-wrap">
      <canvas ref={canvasRef} className="tess-canvas" aria-label="Interactive rotating tesseract (4D hypercube)" role="img" />
      <span className="tess-label">{getPolytope(st.shape).name} · {st.paused ? 'paused' : 'live 4D'}</span>
      <button
        type="button"
        className={`tess-mode${st.dragMode === '4d' ? ' w' : ''}`}
        onClick={() => ctl.set({ dragMode: st.dragMode === '3d' ? '4d' : '3d' })}
        aria-label={`One-finger drag rotates in ${st.dragMode === '3d' ? '3D' : '4D'}. Tap to switch.`}
      >
        1 finger: {st.dragMode === '3d' ? '3D' : '4D'} ⇄
      </button>
    </div>
  )
}

