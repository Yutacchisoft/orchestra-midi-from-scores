// 曲を先回りして音にする係。worklet（音を出す係）から頼まれた分だけ作って渡す
importScripts('font.js');
let I, out, gen = 0, load = 0, left = 0, todo = 0, busy = false, dur = 0, at = 0, rate = 48000; const N = 2048;
const ready = fetch('hikari.wasm').then(r => { if (!r.ok) throw Error('wasm'); return r.arrayBuffer(); }).then(b => WebAssembly.instantiate(b, { wasi_snapshot_preview1: new Proxy({}, { get: (_, k) => (...a) => { if (k == 'clock_time_get') new DataView(I.memory.buffer).setBigUint64(a[2], BigInt(Math.round(performance.now() * 1e6)), true); return 0; } }) })).then(r => { I = r.instance.exports; I._initialize(); });
ready.catch(() => {});
const put = b => { const p = I.alloc(b.length); if (!p) throw Error('memory'); new Uint8Array(I.memory.buffer).set(b, p); return p; };
function make() {
  if (left <= 0) return false;
  I.render(N); const L = new Float32Array(I.memory.buffer, I.left(), N).slice(), R = new Float32Array(I.memory.buffer, I.right(), N).slice();
  out.postMessage({ gen, L, R, t: Math.min(at / rate, dur), end: left <= N }, [L.buffer, R.buffer]); at += N; left -= N; return true;
}
// 1つ作るごとに区切り、途中へ飛ぶ・曲を替えるの合図をすぐ受け取れるようにする
const next = new MessageChannel(); next.port1.onmessage = () => { busy = false; pump(); };
function pump() { if (busy || todo <= 0) return; --todo; if (!make()) { todo = 0; return; } busy = true; next.port2.postMessage(0); }
const start = t => { todo = 0; at = Math.round(t * rate); left = Math.max(N, Math.ceil((dur + 2.5 - t) * rate)); };
onmessage = async e => {
  const m = e.data;
  try {
    if (m.port) { out = m.port; rate = m.rate; out.onmessage = q => { if (q.data.gen == gen) { todo += q.data.n; pump(); } }; }
    if (m.midi) { const my = ++load; left = todo = 0; await ready; if (my != load) return; const f = mergeFonts(m.fonts), pm = put(m.midi), rc = I.load(put(f), f.length, pm, m.midi.length, rate); I.release(pm); if (rc) throw Error('load ' + rc); dur = I.duration(); gen = m.gen; start(0); postMessage({ gen, dur }); out.postMessage({ gen, go: true }); }
    if (m.seek !== undefined && dur) { I.seek(m.seek); gen = m.gen; start(m.seek); out.postMessage({ gen, go: true }); }
  } catch (x) { postMessage({ gen: m.gen, error: String(x) }); }
};
