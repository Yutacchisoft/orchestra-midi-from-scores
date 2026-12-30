// 楽器ごとの小さな .sf2 の設定部分と音を、1つの .sf2 にまとめる（ページと試験の両方で使う）
// parts: [{head: Uint8Array（音を除いた .sf2）, pcm: Int16Array}] → Uint8Array
function mergeFonts(parts) {
  const T = ['phdr', 'pbag', 'pmod', 'pgen', 'inst', 'ibag', 'imod', 'igen', 'shdr'], Z = [38, 4, 10, 4, 22, 4, 10, 4, 46];
  const out = Object.fromEntries(T.map(t => [t, []])), at = Object.fromEntries(T.map(t => [t, 0]));
  let pcm = 0; const zero = new Uint8Array(38); zero.set([48]); out.phdr.push(zero); at.phdr = 1; // 標準の音色の代わりの空の音色（bank 0, program 0）。本物のピアノがあれば後ろへ回さない
  const last = {};
  for (const { head, pcm: s } of parts) {
    const d = new DataView(head.buffer, head.byteOffset, head.byteLength), c = {};
    const id = a => String.fromCharCode(head[a], head[a + 1], head[a + 2], head[a + 3]);
    (function walk(a, b) { while (a + 8 <= b) { const n = d.getUint32(a + 4, true); if (id(a) == 'LIST') walk(a + 12, a + 8 + n); else c[id(a)] = [a + 8, n]; a += 8 + n + (n & 1); } })(12, head.length);
    const off = { ...at }, pc = pcm;
    T.forEach((t, k) => {
      const z = Z[k], [a, n] = c[t], b = head.slice(a, a + n), v = new DataView(b.buffer), add = (p, x) => v.setUint16(p, v.getUint16(p, true) + x, true);
      for (let p = 0; p < n; p += z) {
        if (t == 'phdr') add(p + 24, off.pbag); if (t == 'inst') add(p + 20, off.ibag);
        if (t == 'pbag') { add(p, off.pgen); add(p + 2, off.pmod); } if (t == 'ibag') { add(p, off.igen); add(p + 2, off.imod); }
        if (t == 'pgen' && v.getUint16(p, true) == 41) add(p + 2, off.inst); if (t == 'igen' && v.getUint16(p, true) == 53) add(p + 2, off.shdr);
        if (t == 'shdr') { for (const q of [20, 24, 28, 32]) v.setUint32(p + q, v.getUint32(p + q, true) + pc, true); const y = v.getUint16(p + 44, true); if (y == 2 || y == 4) add(p + 42, off.shdr); }
      }
      out[t].push(b.subarray(0, n - z)); last[t] = b.subarray(n - z); at[t] += n / z - 1;
    });
    pcm += s.length;
  }
  if (parts.some(p => p.piano)) { out.phdr.shift(); }
  T.forEach(t => out[t].push(last[t]));
  const len = t => out[t].reduce((x, b) => x + b.length, 0), pd = 4 + T.reduce((x, t) => x + 8 + len(t), 0), sd = 4 + 8 + pcm * 2;
  const r = new Uint8Array(12 + 8 + sd + 8 + pd), v = new DataView(r.buffer); let a = 0;
  const s4 = s => { for (let i = 0; i < 4; ++i) r[a++] = s.charCodeAt(i); }, u4 = n => { v.setUint32(a, n, true); a += 4; };
  s4('RIFF'); u4(r.length - 8); s4('sfbk'); s4('LIST'); u4(sd); s4('sdta'); s4('smpl'); u4(pcm * 2);
  for (const { pcm: s } of parts) { r.set(new Uint8Array(s.buffer, s.byteOffset, s.byteLength), a); a += s.byteLength; }
  s4('LIST'); u4(pd); s4('pdta'); for (const t of T) { s4(t); u4(len(t)); for (const b of out[t]) { r.set(b, a); a += b.length; } }
  return r;
}
if (typeof module == 'object') module.exports = mergeFonts;
