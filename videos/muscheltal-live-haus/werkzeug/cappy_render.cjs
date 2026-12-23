// Cappy-Haltungen rendern: node cappy_render.cjs <auftraege.json>   [{aus,g,yaw,roll,nick,mund,lid,ol,or,b:[vl,vr,hl,hr],mand}]  g = Größe (1 = 860x960)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const J = JSON.parse(fs.readFileSync(process.argv[2])).filter(j => !fs.existsSync(j.aus)), frag = fs.readFileSync(path.join(__dirname, 'cappy_lebt.frag'), 'utf8'); if (!J.length) return;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-watchdog'] }), p = await b.newPage(); p.setDefaultTimeout(0);
  await p.evaluate(({ frag }) => {
    const cv = document.createElement('canvas'), gl = cv.getContext('webgl2', { preserveDrawingBuffer: true, premultipliedAlpha: false, alpha: true });
    const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, '#version 300 es\nvoid main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, frag)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr)); gl.useProgram(pr); gl.enable(gl.SCISSOR_TEST); window.G = { cv, gl, pr };
  }, { frag });
  let k = 0; const t0 = Date.now();
  for (const j of J) {
    const W = Math.round(860 * (j.g || 1)), H = Math.round(960 * (j.g || 1)), K = 96;
    await p.evaluate(({ W, H }) => { G.cv.width = W; G.cv.height = H; }, { W, H });
    for (let y = 0; y < H; y += K) await p.evaluate(({ j, y, K, W, H }) => { const { gl, pr } = G, u = (n, ...v) => gl['uniform' + v.length + 'f'](gl.getUniformLocation(pr, n), ...v);
      gl.viewport(0, 0, W, H); u('uRes', W, H); u('uMund', j.mund); u('uLid', j.lid); u('uBrille', 2); u('uKopf', j.roll); u('uAcc', 5); u('uSitz', 0); u('uRaum', 0); u('uBein', ...j.b); u('uHub', ...j.h); u('uExt', j.nick, j.ol, j.or, j.mand); u('uCam', j.yaw, 1.30, 0, 3.0);
      for (let x = 0; x < W; x += 256) { gl.scissor(x, y, 256, K); gl.drawArrays(gl.TRIANGLES, 0, 3); } const z = new Uint8Array(4); gl.readPixels(0, y, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, z); }, { j, y, K, W, H });
    const url = await p.evaluate(() => G.cv.toDataURL('image/png')); fs.writeFileSync(j.aus + '.tmp', Buffer.from(url.split(',')[1], 'base64')); fs.renameSync(j.aus + '.tmp', j.aus); if (++k % 10 === 0 || k === J.length) console.log(k, '/', J.length, ((Date.now() - t0) / 1000 / k).toFixed(1), 's je Bild');
  }
  await b.close();
})();
