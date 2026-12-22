#!/usr/bin/env node
// Captura determinística local para o Caso 001.
// Serve uma pasta em 127.0.0.1, abre o chrome-headless-shell já existente,
// avança window.seek(t) ou window.__papercraft.step(dt) e envia JPEGs ao ffmpeg.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';

// REMOTION_PROJETO: pasta do projeto Remotion (onde está o package.json e o node_modules/ws)
// ou o caminho do próprio package.json. Padrão: a pasta atual.
let remotionPkg = path.resolve(process.env.REMOTION_PROJETO || '.');
if (fs.existsSync(remotionPkg) && fs.statSync(remotionPkg).isDirectory()) {
  remotionPkg = path.join(remotionPkg, 'package.json');
}
const requireFromRemotion = createRequire(remotionPkg);
const WebSocket = requireFromRemotion('ws');

const args = Object.fromEntries(process.argv.slice(2).reduce((acc, cur, i, arr) => {
  if (cur.startsWith('--')) acc.push([cur.slice(2), arr[i + 1]?.startsWith('--') ? 'true' : arr[i + 1]]);
  return acc;
}, []));

const root = path.resolve(args.root || '.');
const page = args.page || 'index.html';
const out = path.resolve(args.out || 'out.mp4');
const duration = Number(args.duration || 10);
const fps = Number(args.fps || 30);
const width = Number(args.width || 1080);
const height = Number(args.height || 1920);
const mode = args.mode || 'seek';
const quality = Number(args.quality || 90);
// caminho do chrome-headless-shell: --chrome, ou variável CHROME_HEADLESS, ou binário padrão no PATH
function acharNoPath(nomes) {
  for (const dir of (process.env.PATH || '').split(path.delimiter).filter(Boolean)) {
    for (const nome of nomes) {
      const cand = path.join(dir, nome);
      try { fs.accessSync(cand, fs.constants.X_OK); if (fs.statSync(cand).isFile()) return cand; } catch {}
    }
  }
  return undefined;
}
const chrome = args.chrome || process.env.CHROME_HEADLESS ||
  acharNoPath(['chrome-headless-shell', 'chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable']);
if (!chrome) {
  console.error('ERRO: Chrome headless não informado. Passe --chrome <caminho do chrome-headless-shell> ou defina a variável CHROME_HEADLESS (ex.: CHROME_HEADLESS=/caminho/para/chrome-headless-shell). Também aceito chrome-headless-shell, chromium ou google-chrome se estiverem no PATH. A pasta do projeto Remotion (de onde vem o pacote ws) pode ser indicada em REMOTION_PROJETO.');
  process.exit(1);
}
if (!fs.existsSync(chrome)) {
  console.error(`ERRO: Chrome headless não encontrado em: ${chrome}. Confira o caminho passado em --chrome ou em CHROME_HEADLESS.`);
  process.exit(1);
}
const frames = Math.max(1, Math.round(duration * fps));

const mime = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2',
  '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.mp4': 'video/mp4'
};

const rawPath = out + '.raw.h264';
const server = http.createServer((req, res) => {
  try {
    const url = new URL(req.url, 'http://127.0.0.1');
    if (req.method === 'POST' && url.pathname === '/__upload') {
      fs.mkdirSync(path.dirname(rawPath), { recursive: true });
      const wsFile = fs.createWriteStream(rawPath);
      req.pipe(wsFile);
      wsFile.on('finish', () => { res.writeHead(200); res.end('ok'); });
      wsFile.on('error', () => { res.writeHead(500); res.end('erro'); });
      return;
    }
    let rel = decodeURIComponent(url.pathname).replace(/^\/+/, '');
    if (!rel || rel.endsWith('/')) rel += 'index.html';
    const file = path.resolve(root, rel);
    if (!file.startsWith(root + path.sep) && file !== root) throw new Error('fora da raiz');
    const data = fs.readFileSync(file);
    res.writeHead(200, { 'Content-Type': mime[path.extname(file).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
    res.end(data);
  } catch {
    console.warn('404', req.url);
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('not found');
  }
});

await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const port = server.address().port;
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'cacador-chrome-'));
const chromeProc = spawn(chrome, [
  '--remote-debugging-port=0',
  `--user-data-dir=${profile}`,
  '--no-sandbox',
  '--disable-dev-shm-usage',
  '--disable-extensions',
  '--hide-scrollbars',
  '--force-device-scale-factor=1',
  `--window-size=${width},${height}`,
  ...(args.gpu === 'swiftshader'
    ? ['--enable-unsafe-swiftshader', '--use-gl=angle', '--use-angle=swiftshader']
    : args.gpu === 'egl'
      ? ['--use-gl=egl', '--ignore-gpu-blocklist', '--enable-gpu-rasterization']
      : args.gpu === 'vulkan'
        ? ['--enable-features=Vulkan,VulkanFromANGLE,DefaultANGLEVulkan', '--use-vulkan=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
        : args.gpu === 'angle-gl'
          ? ['--use-gl=angle', '--use-angle=gl-egl', '--ignore-gpu-blocklist']
          : ['--enable-gpu', '--ignore-gpu-blocklist']),
  '--mute-audio',
  'about:blank'
], { stdio: ['ignore', 'pipe', 'pipe'] });

let chromeErr = '';
const browserWs = await new Promise((resolve, reject) => {
  const timer = setTimeout(() => reject(new Error('Chrome não abriu a porta de depuração: ' + chromeErr.slice(-1000))), 30000);
  chromeProc.stderr.on('data', chunk => {
    chromeErr += chunk.toString();
    const m = chromeErr.match(/DevTools listening on (ws:\/\/[^\s]+)/);
    if (m) { clearTimeout(timer); resolve(m[1]); }
  });
  chromeProc.once('exit', code => { clearTimeout(timer); reject(new Error(`Chrome saiu com código ${code}: ${chromeErr.slice(-1000)}`)); });
});

const debugPort = new URL(browserWs).port;
let targets = [];
for (let i = 0; i < 50; i++) {
  try {
    targets = await (await fetch(`http://127.0.0.1:${debugPort}/json/list`)).json();
    if (targets.some(t => t.type === 'page')) break;
  } catch {}
  await new Promise(r => setTimeout(r, 100));
}
const target = targets.find(t => t.type === 'page');
if (!target) throw new Error('Nenhuma página no Chrome headless');

const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => { ws.once('open', resolve); ws.once('error', reject); });
let nextId = 1;
const pending = new Map();
const pageErrors = [];
ws.on('message', raw => {
  const msg = JSON.parse(raw.toString());
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    if (msg.error) reject(new Error(JSON.stringify(msg.error)));
    else resolve(msg.result || {});
  } else if (msg.method === 'Runtime.exceptionThrown') {
    pageErrors.push(msg.params?.exceptionDetails?.exception?.description || msg.params?.exceptionDetails?.text || 'exceção na página');
  } else if (msg.method === 'Runtime.consoleAPICalled') {
    console.log('[page]', msg.params.type, (msg.params.args||[]).map(a=>a.value??a.description??'').join(' '));
  } else if (msg.method === 'Log.entryAdded' && msg.params?.entry?.level === 'error') {
    pageErrors.push(msg.params.entry.text);
  }
});
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const id = nextId++;
  pending.set(id, { resolve, reject });
  ws.send(JSON.stringify({ id, method, params }));
});
const evaluate = async expression => {
  const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.text || 'erro ao avaliar JS');
  return r.result?.value;
};

let ffmpeg;
try {
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Log.enable');
  await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
  const url = `http://127.0.0.1:${port}/${page}`;
  await send('Page.navigate', { url });

  const readyExpr = mode.startsWith('papercraft')
    ? '!!(window.__papercraft && window.__papercraft.ready)'
    : 'typeof window.seek === "function"';
  const deadline = Date.now() + 120000;
  while (Date.now() < deadline) {
    if (await evaluate(readyExpr).catch(() => false)) break;
    if (pageErrors.length) throw new Error('Erro na página: ' + pageErrors.join(' | '));
    await new Promise(r => setTimeout(r, 200));
  }
  if (!(await evaluate(readyExpr))) throw new Error(`Página não ficou pronta (${mode}): ${pageErrors.join(' | ')}`);

  if (mode.endsWith('-webcodecs')) {
    const started = Date.now();
    const isPaper = mode.startsWith('papercraft');
    const result = await evaluate(`(async () => {
      const canvas = document.querySelector('canvas');
      if (!canvas) throw new Error('canvas não encontrado');
      if (!window.VideoEncoder || !window.VideoFrame) throw new Error('WebCodecs indisponível');
      const config = { codec: 'avc1.640028', width: ${width}, height: ${height}, bitrate: 14000000, framerate: ${fps}, avc: { format: 'annexb' } };
      const support = await VideoEncoder.isConfigSupported(config);
      if (!support.supported) throw new Error('H.264 WebCodecs não suportado: ' + JSON.stringify(support));
      const chunks = [];
      let encoderError = null;
      const encoder = new VideoEncoder({
        output: chunk => { const b = new Uint8Array(chunk.byteLength); chunk.copyTo(b); chunks.push(b); },
        error: e => { encoderError = e; }
      });
      encoder.configure(config);
      ${isPaper ? 'window.__papercraft.restart(); window.__papercraft.step(0);' : ''}
      for (let i = 0; i < ${frames}; i++) {
        ${isPaper
          ? `if (i > 0) window.__papercraft.step(${1 / fps}, ${fps});`
          : `window.seek(i / ${fps});`}
        const frame = new VideoFrame(canvas, { timestamp: Math.round(i * 1000000 / ${fps}), duration: Math.round(1000000 / ${fps}) });
        encoder.encode(frame, { keyFrame: i % 60 === 0 });
        frame.close();
        while (encoder.encodeQueueSize > 8) await new Promise(r => setTimeout(r, 5));
        if (encoderError) throw encoderError;
        if ((i+1)%10===0) console.log('frame', i+1, performance.now());
      }
      await encoder.flush();
      encoder.close();
      const blob = new Blob(chunks, { type: 'video/h264' });
      const resp = await fetch('/__upload', { method: 'POST', body: blob });
      if (!resp.ok) throw new Error('upload local falhou');
      return { bytes: blob.size, chunks: chunks.length, canvas: [canvas.width, canvas.height] };
    })()`);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await new Promise((resolve, reject) => {
      const ff = spawn('ffmpeg', [
        '-y', '-v', 'error', '-framerate', String(fps), '-i', rawPath,
        '-an', '-vf', `scale=${width}:${height}:flags=lanczos,format=yuv420p`,
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-r', String(fps),
        '-movflags', '+faststart', out
      ], { stdio: ['ignore', 'pipe', 'pipe'] });
      let err = '';
      ff.stderr.on('data', c => { err += c.toString(); });
      ff.once('error', reject);
      ff.once('exit', code => code === 0 ? resolve() : reject(new Error(`ffmpeg saiu ${code}: ${err.slice(-1000)}`)));
    });
    if (pageErrors.length) console.warn('Erros da página:', pageErrors.join(' | '));
    console.log(JSON.stringify({ out, frames, duration, fps, width, height, seconds: (Date.now() - started) / 1000, webcodecs: result }));
  } else {
  fs.mkdirSync(path.dirname(out), { recursive: true });
  ffmpeg = spawn('ffmpeg', [
    '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', 'pipe:0',
    '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-r', String(fps), '-movflags', '+faststart', out
  ], { stdio: ['pipe', 'pipe', 'pipe'] });
  let ffErr = '';
  ffmpeg.stderr.on('data', c => { ffErr += c.toString(); });
  const ffDone = new Promise((resolve, reject) => {
    ffmpeg.once('error', reject);
    ffmpeg.once('exit', code => code === 0 ? resolve() : reject(new Error(`ffmpeg saiu ${code}: ${ffErr.slice(-1000)}`)));
  });

  if (mode === 'papercraft') await evaluate('window.__papercraft.restart(); window.__papercraft.step(0); true');
  const started = Date.now();
  for (let i = 0; i < frames; i++) {
    if (mode === 'papercraft') {
      if (i > 0) await evaluate(`window.__papercraft.step(${1 / fps}, ${fps}); true`);
    } else {
      await evaluate(`window.seek(${(i / fps).toFixed(6)}); true`);
    }
    const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality, captureBeyondViewport: false, fromSurface: true });
    const buf = Buffer.from(shot.data, 'base64');
    if (!ffmpeg.stdin.write(buf)) await new Promise(r => ffmpeg.stdin.once('drain', r));
    if ((i + 1) % Math.max(1, Math.round(fps * 5)) === 0 || i + 1 === frames) {
      console.log(`${i + 1}/${frames} quadros em ${((Date.now() - started) / 1000).toFixed(1)}s`);
    }
  }
  ffmpeg.stdin.end();
  await ffDone;
  if (pageErrors.length) console.warn('Erros da página:', pageErrors.join(' | '));
  console.log(JSON.stringify({ out, frames, duration, fps, width, height, seconds: (Date.now() - started) / 1000 }));
  }
} finally {
  try { ws.close(); } catch {}
  try { chromeProc.kill('SIGTERM'); } catch {}
  server.close();
  fs.rmSync(profile, { recursive: true, force: true });
}
