// node render.cjs aus.png breite hoehe '{"mund":0,...}'
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-watchdog'] });
  const p = await b.newPage(); p.setDefaultTimeout(0); p.on('console', m => console.log(m.text())); const frag = fs.readFileSync('cappy.frag', 'utf8');
  for (const j of jobs) {
    const t0 = Date.now();
    await p.evaluate(({ frag, W, H }) => {
      const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const gl = cv.getContext('webgl2', { preserveDrawingBuffer: true, premultipliedAlpha: false, alpha: true });
      const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
      const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, '#version 300 es\nvoid main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, frag)); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr)); gl.useProgram(pr); gl.enable(gl.SCISSOR_TEST); window.G = { cv, gl, pr };
    }, { frag, W: j.w, H: j.h });
    const K = 64;
    for (let y = 0; y < j.h; y += K) await p.evaluate(({ j, y, K }) => { const { gl, pr } = window.G, u = (n, ...v) => gl['uniform' + v.length + 'f'](gl.getUniformLocation(pr, n), ...v);
      gl.viewport(0, 0, j.w, j.h); u('uRes', j.w, j.h); u('uMund', j.mund || 0); u('uLid', j.lid || 0); u('uBrille', j.brille || 0); u('uKopf', j.kopf || 0); u('uAcc', j.acc || 0); u('uGang', j.gang ?? -1); u('uSitz', j.sitz || 0); u('uRaum', j.raum || 0); u('uCam', j.yaw ?? .62, j.zy ?? 1.27, j.zx ?? .22, j.breite ?? 3.5);
      for (let x = 0; x < j.w; x += 256) { gl.scissor(x, y, 256, K); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.finish(); } const z = new Uint8Array(4); gl.readPixels(0, y, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, z); }, { j, y, K });
    const url = await p.evaluate(() => window.G.cv.toDataURL('image/png')); fs.writeFileSync(j.aus, Buffer.from(url.split(',')[1], 'base64')); console.log(j.aus, ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  }
  await b.close();
})();
